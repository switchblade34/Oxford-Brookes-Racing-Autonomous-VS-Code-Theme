#!/usr/bin/env python3
"""
Builds the .vsix with Python's standard library only (no Node.js or vsce needed).

    python3 scripts/package_vsix.py

The package manifest mirrors what `vsce package` writes, so the file can be uploaded
to the Visual Studio Marketplace and Open VSX. Output: <name>-<version>.vsix in the repo root.
"""
import json
import os
import zipfile
from xml.sax.saxutils import escape

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

with open(os.path.join(ROOT, "package.json"), encoding="utf-8") as f:
    pkg = json.load(f)

name, version, publisher = pkg["name"], pkg["version"], pkg["publisher"]
repo = pkg.get("repository", {}).get("url", "").removesuffix(".git")
bugs = pkg.get("bugs", {}).get("url", "")
home = pkg.get("homepage", "")
banner = pkg.get("galleryBanner", {})
tags = ",".join(pkg.get("keywords", []))

files = ["package.json", "README.md", "CHANGELOG.md", "LICENSE", pkg["icon"]]
files += [t["path"].lstrip("./") for t in pkg["contributes"]["themes"]]

props = {
    "Microsoft.VisualStudio.Code.Engine": pkg["engines"]["vscode"],
    "Microsoft.VisualStudio.Code.ExtensionDependencies": "",
    "Microsoft.VisualStudio.Code.ExtensionPack": "",
    "Microsoft.VisualStudio.Code.ExtensionKind": "ui,workspace",
    "Microsoft.VisualStudio.Code.LocalizedLanguages": "",
    "Microsoft.VisualStudio.Code.EnabledApiProposals": "",
    "Microsoft.VisualStudio.Code.ExecutesCode": "false",
    "Microsoft.VisualStudio.Services.Links.Source": repo,
    "Microsoft.VisualStudio.Services.Links.Getstarted": repo,
    "Microsoft.VisualStudio.Services.Links.GitHub": repo,
    "Microsoft.VisualStudio.Services.Links.Support": bugs,
    "Microsoft.VisualStudio.Services.Links.Learn": home,
    "Microsoft.VisualStudio.Services.GitHubFlavoredMarkdown": "true",
    "Microsoft.VisualStudio.Services.Content.Pricing": "Free",
}
props_xml = "\n".join(f'      <Property Id="{k}" Value="{escape(v)}" />' for k, v in props.items())

manifest = f'''<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011" xmlns:d="http://schemas.microsoft.com/developer/vsx-schema-design/2011">
  <Metadata>
    <Identity Language="en-US" Id="{name}" Version="{version}" Publisher="{publisher}" />
    <DisplayName>{escape(pkg["displayName"])}</DisplayName>
    <Description xml:space="preserve">{escape(pkg["description"])}</Description>
    <Tags>{escape(tags)}</Tags>
    <Categories>{",".join(pkg["categories"])}</Categories>
    <GalleryFlags>Public</GalleryFlags>
    <Properties>
{props_xml}
    </Properties>
    <License>extension/LICENSE</License>
    <Icon>extension/{pkg["icon"]}</Icon>
    <GalleryBanner Color="{banner.get("color", "#000000")}" Theme="{banner.get("theme", "dark")}" />
  </Metadata>
  <Installation>
    <InstallationTarget Id="Microsoft.VisualStudio.Code" Version="{pkg["engines"]["vscode"]}" />
  </Installation>
  <Dependencies />
  <Assets>
    <Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true" />
    <Asset Type="Microsoft.VisualStudio.Services.Content.Details" Path="extension/README.md" Addressable="true" />
    <Asset Type="Microsoft.VisualStudio.Services.Content.Changelog" Path="extension/CHANGELOG.md" Addressable="true" />
    <Asset Type="Microsoft.VisualStudio.Services.Content.License" Path="extension/LICENSE" Addressable="true" />
    <Asset Type="Microsoft.VisualStudio.Services.Icons.Default" Path="extension/{pkg["icon"]}" Addressable="true" />
  </Assets>
</PackageManifest>
'''

content_types = '''<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension=".json" ContentType="application/json" />
  <Default Extension=".md" ContentType="text/markdown" />
  <Default Extension=".png" ContentType="image/png" />
  <Default Extension=".vsixmanifest" ContentType="text/xml" />
  <Default Extension=".xml" ContentType="text/xml" />
  <Override PartName="/extension/LICENSE" ContentType="text/plain" />
</Types>
'''

out = os.path.join(ROOT, f"{name}-{version}.vsix")
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("[Content_Types].xml", content_types)
    z.writestr("extension.vsixmanifest", manifest)
    for rel in files:
        z.write(os.path.join(ROOT, rel), f"extension/{rel}")

print(f"Packed {os.path.basename(out)} ({os.path.getsize(out)} bytes), {len(files)} files")
