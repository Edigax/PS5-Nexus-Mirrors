from catalog import save_catalog, load_catalog, filename_stem
import json
import subprocess
import re
import hashlib
import urllib.request
import sys
import os
import zipfile
import tempfile
import shutil
from datetime import datetime

JSON_FILE = "payloads.json"
PAYLOADS_DIR = "payloads"
BASE_URL = "https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.1"
PACK_NAME = "ps5-nexus-mirrors-pack-v1.0.1.zip"
PACK_CORE_IDS = ("kstuff-ng", "shadowmountplus", "ftpsrv", "websrv", "ps5debug-ng")
STATS_FILE = "download_stats.json"

def get_repo_info(url):
    # Extract domain, owner and repo from various Git URL formats
    match = re.search(r"https?://([^/]+)/([^/]+)/([^/]+)", url)
    if match:
        domain = match.group(1)
        owner = match.group(2)
        repo = match.group(3).rstrip('/')
        if repo.endswith('.git'):
            repo = repo[:-4]
        if repo == 'releases':
            parts = url.split('/')
            try:
                idx = parts.index(domain)
                owner = parts[idx+1]
                repo = parts[idx+2]
            except ValueError:
                pass
        return domain, owner, repo
    return None, None, None

def get_latest_release(domain, owner, repo):
    try:
        if domain == "github.com":
            cmd = ["gh", "api", f"repos/{owner}/{repo}/releases/latest"]
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            return json.loads(result.stdout)
        else:
            api_url = f"https://{domain}/api/v1/repos/{owner}/{repo}/releases/latest"
            req = urllib.request.Request(api_url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req) as response:
                return json.loads(response.read().decode('utf-8'))
    except Exception as e:
        print(f"Error fetching {domain}/{owner}/{repo}: {e}")
        return None

def download_file(url, filename):
    """Stage a bounded download; never leave a partial release asset behind."""
    if not filename or filename in (".", "..") or "/" in filename or "\\" in filename:
        raise ValueError("Unsafe payload filename")
    os.makedirs(PAYLOADS_DIR, exist_ok=True)
    filepath = os.path.join(PAYLOADS_DIR, filename)
    temporary = filepath + ".part"
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'PS5-Nexus-Mirrors'})
        with urllib.request.urlopen(req, timeout=60) as response, open(temporary, 'wb') as output:
            total = 0
            while True:
                chunk = response.read(1024 * 1024)
                if not chunk:
                    break
                total += len(chunk)
                if total > 512 * 1024 * 1024:
                    raise ValueError("Payload exceeds 512 MiB limit")
                output.write(chunk)
        if not total:
            raise ValueError("Empty payload download")
        os.replace(temporary, filepath)
        return True
    except Exception as exc:
        print(f"  Error downloading {filename}: {exc}")
        return False
    finally:
        if os.path.exists(temporary):
            os.remove(temporary)


def calculate_checksum(filepath):
    sha256 = hashlib.sha256()
    try:
        with open(filepath, 'rb') as f:
            while True:
                chunk = f.read(8192)
                if not chunk:
                    break
                sha256.update(chunk)
        return sha256.hexdigest()
    except Exception as e:
        print(f"  Error calculating checksum: {e}")
        return None

def reorder_item(item):
    order = ["id", "name", "filename", "url", "source", "source_direct", "asset_pattern", "extract_file", "description", "last_update", "version", "category", "checksum", "icon_key"]
    new_item = {}
    for key in order:
        if key in item:
            new_item[key] = item[key]
    for key in item:
        if key not in new_item:
            new_item[key] = item[key]
    return new_item

def update_readme():
    try:
        payloads = load_catalog()
    except Exception:
        print(f"Error: {JSON_FILE} not found. Cannot update README.")
        return

    table_rows = [
        "| Payload | Version | Description | Last Updated | Source | Download |",
        "| --- | --- | --- | --- | --- | --- |"
    ]
    
    for item in payloads:
        name = item.get("name", "Unknown")
        version = item.get("version", "Unknown")
        description = item.get("description", "")
        last_update = item.get("last_update", "Unknown")
        source = item.get("source", "#")
        url = item.get("url", "#")
        
        if not description:
            description = "No description provided."
            
        table_rows.append(f"| **{name}** | `{version}` | {description} | `{last_update}` | [Source]({source}) | [Download]({url}) |")
        
    table_content = "\n".join(table_rows)
    readme_path = "README.md"
    
    template = f"""# PS5 Nexus Mirrors

<p align="center">
  <img src="assets/icon.svg" width="84" alt="PS5 Nexus Mirrors Logo" />
</p>

> [!WARNING]
> **Beta / Pre-release Notice:** This project is in **Beta**. Jailbreak payloads interact directly with low-level PS5 kernel and system services and may cause **system instability, unexpected reboots, or kernel panics**.

Curated, verified essential PS5 payloads feed for **PS5 Nexus** (`PS5-Nexus-Manager`, `PS5-Nexus-Loader`, and **`ps5-nexus-mirrors-pack-v1.0.1.zip`**). Focused strictly on core stability with rapid release syncing and zero bloat.

## Starter Bundle (`ps5-nexus-mirrors-pack-v1.0.1.zip`)

Download [`ps5-nexus-mirrors-pack-v1.0.1.zip`](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.1/ps5-nexus-mirrors-pack-v1.0.1.zip) from the [`ps5-nexus-mirrors-v1.0.1` pre-release](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/tag/ps5-nexus-mirrors-v1.0.1) and extract `nexus_autoloader/` to USB (`/mnt/usb0/nexus_autoloader/`) or `/data/nexus_autoloader/`.

## Available Essential Payloads

<!-- PAYLOADS_START -->
{table_content}
<!-- PAYLOADS_END -->

## Support & Suggestions

Please open an issue in [Issues](https://github.com/Edigax/PS5-Nexus-Mirrors/issues/new) to report any broken payload release or suggest an essential addition.
"""

    if not os.path.exists(readme_path):
        print(f"Creating {readme_path}...")
        with open(readme_path, "w") as f:
            f.write(template)
    else:
        print(f"Updating {readme_path}...")
        with open(readme_path, "r") as f:
            content = f.read()
            
        start_marker = "<!-- PAYLOADS_START -->"
        end_marker = "<!-- PAYLOADS_END -->"
        
        if start_marker in content and end_marker in content:
            pattern = re.compile(f"{start_marker}.*?{end_marker}", re.DOTALL)
            new_content = pattern.sub(f"{start_marker}\\n{table_content}\\n{end_marker}", content)
            with open(readme_path, "w") as f:
                f.write(new_content)
        else:
            print("Markers not found in README.md. Appending table at the end.")
            with open(readme_path, "a") as f:
                f.write(f"\\n## Available Payloads\\n\\n{start_marker}\\n{table_content}\\n{end_marker}\\n")


def get_mirror_assets():
    owner = "Edigax"
    repo = "PS5-Nexus-Mirrors"
    try:
        cmd = ["gh", "api", f"repos/{owner}/{repo}/releases/tags/ps5-nexus-mirrors-v1.0.1"]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode == 0:
            release_info = json.loads(result.stdout)
            return {asset["name"] for asset in release_info.get("assets", [])}
    except Exception as e:
        print(f"Error fetching mirror assets: {e}")
    return set()

def build_nexus_pack(payloads):
    """Publish only a complete starter pack, including unchanged mirrored files."""
    os.makedirs(PAYLOADS_DIR, exist_ok=True)
    by_id = {p.get("id"): p for p in payloads}
    bundled = []
    for pid in PACK_CORE_IDS:
        entry = by_id.get(pid)
        if not entry:
            raise ValueError(f"Starter pack is missing catalog entry: {pid}")
        filename = entry.get("filename", "")
        if not filename or filename in (".", "..") or "/" in filename or "\\" in filename:
            raise ValueError(f"Unsafe starter-pack filename: {filename!r}")
        expected = entry.get("checksum", "")
        if not isinstance(expected, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", expected):
            raise ValueError(f"Missing or invalid SHA-256 for {pid}")
        src_path = os.path.join(PAYLOADS_DIR, filename)
        if not os.path.isfile(src_path):
            # Unchanged files are absent on a clean Actions runner. Retrieve the
            # existing mirror asset, not an unpinned newer upstream release.
            if not download_file(f"{BASE_URL}/{filename}", filename):
                raise RuntimeError(f"Cannot complete starter pack: {pid}")
        if calculate_checksum(src_path) != expected.lower():
            raise ValueError(f"Starter-pack checksum mismatch: {pid}")
        bundled.append((entry, src_path))

    lines = ["# PS5 Nexus Pack - Starter autoload.txt", "# Place nexus_autoloader/ on USB root or /data/nexus_autoloader/", ""]
    for entry, _ in bundled:
        fname = entry["filename"]
        if entry.get("id") in ("kstuff-ng", "shadowmountplus", "ftpsrv"):
            lines.append(fname)
            lines.append("!1000")
        else:
            lines.append("# " + fname)
    pack_path = os.path.join(PAYLOADS_DIR, PACK_NAME)
    temporary = pack_path + ".part"
    try:
        with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for entry, src_path in bundled:
                zf.write(src_path, f"nexus_autoloader/{entry['filename']}")
            zf.writestr("nexus_autoloader/autoload.txt", "\n".join(lines).rstrip() + "\n")
        os.replace(temporary, pack_path)
    finally:
        if os.path.exists(temporary):
            os.remove(temporary)
    print(f"Built {pack_path} ({len(bundled)} verified essential payloads + autoload.txt).")


def update_payloads(target_name=None):
    os.makedirs(PAYLOADS_DIR, exist_ok=True)
    if not os.path.exists(JSON_FILE):
        print(f"Error: {JSON_FILE} not found.")
        raise FileNotFoundError(JSON_FILE)
    payloads = load_catalog()

    if target_name and not any(item.get("name") == target_name for item in payloads):
        raise ValueError(f"Unknown payload name: {target_name}")

    mirror_assets = get_mirror_assets()

    updated = False
    for item in payloads:
        if target_name and item.get("name") != target_name:
            continue

        source = item.get("source")
        if not source:
            # Handle ps5debug case
            if item.get("name") == "ps5debug":
                if not item["url"].startswith(BASE_URL):
                     item["url"] = f"{BASE_URL}/{item['filename']}"
                     updated = True
            continue
            
        domain, owner, repo_name = get_repo_info(source)
        if not owner:
            continue
            
        print(f"Checking {owner}/{repo_name} on {domain}...")
        release = get_latest_release(domain, owner, repo_name)
        if not release:
            continue
            
        assets = release.get("assets", [])
        if not assets:
            continue
            
        asset_pattern = item.get("asset_pattern")
        has_extract = "extract_file" in item
        preferred_ext = ".bin" if "etaHEN" in repo_name else ".elf"
        
        def score_asset(name):
            name_lower = name.lower()
            
            # If we already have extract_file, we might be looking for a zip
            if has_extract and name.endswith(".zip"):
                return 20
                
            if not (name.endswith(".elf") or name.endswith(".bin") or (has_extract and name.endswith(".zip"))):
                if not name.endswith(preferred_ext):
                    return -1
            
            if asset_pattern and not re.search(asset_pattern, name, re.IGNORECASE):
                return -1
            
            score = 0
            if name.endswith(preferred_ext):
                score += 5
            if "ps5" in name_lower:
                score += 10
            if "ps4" in name_lower:
                score -= 10
            
            repo_or_item_name = f"{repo_name} {item.get('name', '')}".lower()
            if "install" in name_lower and "install" not in repo_or_item_name:
                score -= 5
            if "helper" in name_lower and "helper" not in repo_or_item_name:
                score -= 10
            if "stub" in name_lower and "stub" not in repo_or_item_name:
                score -= 10
            
            raw_words = re.findall(r'[a-z0-9]+', repo_or_item_name)
            meaningful_words = [w for w in raw_words if len(w) > 2 and w not in {"ps5", "ps4", "release", "payload"}]
            for w in meaningful_words:
                if w in name_lower:
                    score += 3

            score -= len(name) / 100.0 
            return score

        prev_source = item.get("source_direct", "")
        prev_name = prev_source.split("/")[-1] if prev_source else None
        old_version = item.get("version")
        new_version = release["tag_name"]

        # 1. First check if only the version part of the last file name changed
        selected_asset = None
        if prev_name and old_version and new_version and not any(bad in prev_name.lower() for bad in ["helper", "stub"]):
            old_raw = old_version.lstrip("v")
            new_raw = new_version.lstrip("v")
            expected_names = [
                prev_name.replace(old_version, new_version),
                prev_name.replace(old_raw, new_raw),
                prev_name.replace("v" + old_raw, "v" + new_raw),
                prev_name.replace(old_raw, "v" + new_raw),
                prev_name.replace("v" + old_raw, new_raw),
                prev_name
            ]
            for exp in expected_names:
                for asset in assets:
                    if asset["name"] == exp:
                        if not asset_pattern or re.search(asset_pattern, asset["name"], re.IGNORECASE):
                            selected_asset = asset
                            break
                if selected_asset:
                    break

        # 2. Fallback to scoring if no direct version match
        if not selected_asset:
            best_score = -2
            for asset in assets:
                score = score_asset(asset["name"])
                if score > best_score:
                    best_score = score
                    selected_asset = asset
            if best_score <= -1:
                selected_asset = None
        
        if selected_asset:
            gh_url = selected_asset["browser_download_url"]
            original_filename = selected_asset["name"]
            new_version = release["tag_name"]
            new_date = release["published_at"][:10]
            is_zip = original_filename.endswith(".zip")
            
            proposed_name = repo_name
            final_name = item.get("name", proposed_name)
            
            # Format: <stem>_<version>.<ext>; the stem never follows `name`.
            if is_zip:
                ext = "elf"
            else:
                ext = original_filename.rsplit('.', 1)[1] if '.' in original_filename else "bin"
            
            new_filename = f"{filename_stem(item)}_{new_version}.{ext}"
            
            filepath = os.path.join(PAYLOADS_DIR, new_filename)
            needs_download = (
                item.get("version") != new_version or 
                item.get("filename") != new_filename or
                item.get("source_direct") != gh_url or
                new_filename not in mirror_assets
            )
            
            if needs_download:
                print(f"  Update found: {item.get('version', 'none')} -> {new_version}")
                
                # Delete old file
                if item.get("filename") and item["filename"] != new_filename:
                    old_path = os.path.join(PAYLOADS_DIR, item["filename"])
                    if os.path.exists(old_path):
                        print(f"  Removing old file {item['filename']}...")
                        os.remove(old_path)

                success = False
                extract_file = item.get("extract_file")
                
                if is_zip:
                    print(f"  Processing ZIP update: {original_filename}")
                    with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
                        tmp_path = tmp_file.name
                    
                    try:
                        req = urllib.request.Request(gh_url, headers={'User-Agent': 'Mozilla/5.0'})
                        with urllib.request.urlopen(req) as response:
                            with open(tmp_path, 'wb') as f:
                                f.write(response.read())
                        
                        with zipfile.ZipFile(tmp_path, 'r') as z:
                            if not extract_file:
                                elf_files = [f for f in z.namelist() if f.lower().endswith('.elf')]
                                if len(elf_files) == 1:
                                    extract_file = elf_files[0]
                                    print(f"  Auto-detected internal file: {extract_file}")
                                elif len(elf_files) > 1:
                                    print(f"  Error: Multiple .elf files in zip and no extract_file in JSON.")
                                    os.remove(tmp_path)
                                    continue
                                else:
                                    print(f"  Error: No .elf files found in zip.")
                                    os.remove(tmp_path)
                                    continue
                            
                            print(f"  Extracting {extract_file} to {new_filename}...")
                            with z.open(extract_file) as source_f, open(filepath, 'wb') as target_f:
                                shutil.copyfileobj(source_f, target_f)
                        os.remove(tmp_path)
                        success = True
                    except Exception as e:
                        print(f"  Error processing zip update: {e}")
                        if os.path.exists(tmp_path):
                            os.remove(tmp_path)
                else:
                    success = download_file(gh_url, new_filename)
                    # If we switched from zip to direct file, remove extract_file
                    if success and "extract_file" in item:
                        del item["extract_file"]

                if success:
                    item["name"] = final_name
                    item["version"] = new_version
                    item["filename"] = new_filename
                    item["url"] = f"{BASE_URL}/{new_filename}"
                    item["source_direct"] = gh_url
                    item["last_update"] = new_date
                    item["checksum"] = calculate_checksum(filepath)
                    if extract_file and is_zip:
                        item["extract_file"] = extract_file
                    updated = True
                else:
                    print(f"  Skipping update due to download failure.")
            else:
                print(f"  Already up to date ({new_version})")
        else:
            print(f"  No suitable asset found for {source}")
                
    for item in payloads:
        if item.get("filename"):
            item["url"] = f"{BASE_URL}/{item['filename']}"
            
    payloads.sort(key=lambda x: x.get("last_update", ""), reverse=True)
    payloads = [reorder_item(p) for p in payloads]
    
    # A failed pack must stop the workflow before catalog publication.
    build_nexus_pack(payloads)
    save_catalog(payloads)
    
    if updated:
        print(f"\nSuccessfully updated files and sorted {JSON_FILE}")
    else:
        print(f"\nSorted {JSON_FILE} (no new files downloaded).")
        
    update_readme()
    # Keep older release assets available for existing cached catalogs.

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else None
    update_payloads(target)
