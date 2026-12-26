"""Extract line-independent policy facts from explicitly selected mobile configuration files."""
import argparse
import json
import plistlib
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.parsers.expat import ExpatError

ANDROID = "{http://schemas.android.com/apk/res/android}"
COMPONENTS = {"activity", "activity-alias", "receiver", "service", "provider"}
FIELDS = {
    "uses-sdk": ("minSdkVersion", "targetSdkVersion"),
    "application": ("debuggable", "allowBackup", "fullBackupContent", "dataExtractionRules",
                    "usesCleartextTraffic", "networkSecurityConfig", "permission"),
    "uses-permission": ("name", "maxSdkVersion"),
}
COMPONENT_FIELDS = ("name", "exported", "permission", "readPermission", "writePermission",
                    "grantUriPermissions", "targetActivity", "authorities")
POLICY_FIELDS = {
    "base-config": ("cleartextTrafficPermitted",),
    "domain-config": ("cleartextTrafficPermitted",),
    "domain": ("includeSubdomains",),
    "certificates": ("src", "overridePins"),
    "pin-set": ("expiration",),
    "cloud-backup": ("disableIfNoEncryptionCapabilities",),
    "include": ("domain", "path"),
    "exclude": ("domain", "path"),
}
APPLE_KEYS = ("NSAppTransportSecurity", "get-task-allow", "com.apple.security.application-groups",
              "keychain-access-groups", "com.apple.developer.associated-domains",
              "NSPrivacyTracking", "NSPrivacyTrackingDomains")


def xml_facts(root):
    if root.tag == "manifest":
        for element in root.iter():
            if element.tag in COMPONENTS:
                fields = COMPONENT_FIELDS
            elif element.tag in FIELDS:
                fields = FIELDS[element.tag]
            else:
                continue
            values = {key: element.attrib[ANDROID + key] for key in fields if ANDROID + key in element.attrib}
            if element.tag in COMPONENTS:
                filters = element.findall("intent-filter")
                values["intentFilterCount"] = len(filters)
                if filters:
                    values["intentFilters"] = [
                        {"actions": [item.get(ANDROID + "name") for item in group.findall("action")],
                         "categories": [item.get(ANDROID + "name") for item in group.findall("category")],
                         "data": [{key[len(ANDROID):]: value for key, value in item.attrib.items()
                                   if key.startswith(ANDROID)} for item in group.findall("data")]}
                        for group in filters
                    ]
            yield {"element": element.tag, "attributes": values}
        return
    if root.tag not in {"network-security-config", "data-extraction-rules", "full-backup-content"}:
        raise ValueError(f"unsupported Android XML root {root.tag!r}")

    def traverse(element, location):
        values = {key: element.attrib[key] for key in POLICY_FIELDS.get(element.tag, ())
                  if key in element.attrib}
        if element.tag == "domain":
            values["domain"] = (element.text or "").strip()
        yield {"element": location, "attributes": values}
        for index, child in enumerate(element, 1):
            yield from traverse(child, f"{location}/{child.tag}[{index}]")

    yield from traverse(root, root.tag)


def read_facts(path):
    if path.suffix.lower() == ".apk":
        try:
            from pyaxmlparser.axmlprinter import AXMLPrinter
        except ImportError as error:
            raise ValueError("APK input requires pyaxmlparser. Alternatively pass a decoded AndroidManifest.xml.") from error
        with zipfile.ZipFile(path) as package:
            entries = [entry for entry in package.infolist() if entry.filename == "AndroidManifest.xml"]
            if len(entries) != 1:
                raise ValueError("expected one packaged AndroidManifest.xml")
            with package.open(entries[0]) as stream:
                raw = stream.read(16 * 1024 * 1024 + 1)
        if len(raw) > 16 * 1024 * 1024:
            raise ValueError("packaged manifest exceeds the parser's 16 MiB input limit")
        manifest = AXMLPrinter(raw)
        root = manifest.get_xml_obj()
        if not manifest.is_valid() or root is None or root.tag != "manifest":
            raise ValueError("invalid packaged Android manifest")
        return list(xml_facts(root))
    if path.suffix.lower() in {".plist", ".xcprivacy", ".entitlements"}:
        with path.open("rb") as stream:
            data = plistlib.load(stream)
        if not isinstance(data, dict):
            raise ValueError("expected a property-list dictionary")
        facts = [{"key": key, "value": data[key]} for key in APPLE_KEYS if key in data]
        for key, value in data.items():
            if key in APPLE_KEYS:
                continue
            base_key = key.split("~", 1)[0].split("-", 1)[0]
            if base_key.startswith("NS") and base_key.endswith("UsageDescription"):
                facts.append({"key": key, "value": value})
            elif path.suffix.lower() == ".entitlements" or key.startswith("com.apple.developer."):
                fact = {"key": key}
                if isinstance(value, bool):
                    fact["value"] = value
                facts.append(fact)
        return facts
    return list(xml_facts(ET.parse(path).getroot()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    failed = False
    for path in parser.parse_args().files:
        try:
            print(json.dumps({"file": str(path), "facts": read_facts(path)}, allow_nan=False))
        except (zipfile.BadZipFile, OSError, ValueError, TypeError, ET.ParseError, plistlib.InvalidFileException,
                ExpatError, OverflowError, RecursionError) as error:
            print(f"{path}: {type(error).__name__}: {error}", file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
