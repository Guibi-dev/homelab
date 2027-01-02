import os
import xml.etree.ElementTree as ET
from pathlib import Path
from tempfile import TemporaryDirectory


def load(path, tag):
    root = ET.parse(path).getroot() if path.exists() else ET.Element(tag)
    if root.tag != tag:
        raise ValueError(f"Unexpected XML root in {path}")
    return root


def child(parent, tag):
    node = parent.find(tag)
    return ET.SubElement(parent, tag) if node is None else node


def save(path, root):
    path.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=path.parent) as tmp:
        file = Path(tmp) / path.name
        file.touch(mode=0o600)
        ET.ElementTree(root).write(file, encoding="utf-8", xml_declaration=True)
        file.replace(path)


sso = Path("/config/plugins/configurations/SSO-Auth.xml")
root = load(sso, "PluginConfiguration")
providers = child(root, "OidConfigs")
for item in providers.findall("item"):
    if item.findtext("key/string") == "pocketid":
        settings = item.find("value/PluginConfiguration")
        break
else:
    item = ET.SubElement(providers, "item")
    child(child(item, "key"), "string").text = "pocketid"
    settings = child(child(item, "value"), "PluginConfiguration")
    child(settings, "EnableAuthorization").text = "true"
    child(settings, "EnableAllFolders").text = "true"
    child(settings, "AvatarUrlFormat").text = "@{picture}"
    child(child(settings, "OidScopes"), "string").text = "groups"
    child(settings, "RoleClaim").text = "groups"
    child(child(settings, "Roles"), "string").text = "media"
    child(child(settings, "AdminRoles"), "string").text = "admin"

for tag, key in (
    ("OidEndpoint", "issuer_url"),
    ("OidClientId", "client_id"),
    ("OidSecret", "client_secret"),
):
    value = os.environ[key].strip()
    if not value:
        raise ValueError(f"Empty Pocket ID {tag}")
    child(settings, tag).text = value
child(settings, "Enabled").text = "true"
child(settings, "NewPath").text = "true"
child(settings, "SchemeOverride").text = "https"
save(sso, root)

path = Path("/config/config/branding.xml")
branding = load(path, "BrandingOptions")
disclaimer = child(branding, "LoginDisclaimer")
login = "/sso/OID/start/pocketid"
if login not in (disclaimer.text or ""):
    button = (
        f'<a class="raised block emby-button" href="{login}">Sign in with Pocket ID</a>'
    )
    disclaimer.text = "\n".join(filter(None, [disclaimer.text, button]))
    save(path, branding)
