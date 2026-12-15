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

JSON_FILE = "payloads.json"
PACKS_FILE = "packs.json"
PAYLOADS_DIR = "payloads"
BASE_URL = "https://github.com/Edigax/PS5-Nexus-Mirrors/releases/download/ps5-nexus-mirrors-v1.0.0"
PAGES_URL = "https://edigax.github.io/PS5-Nexus-Mirrors/"
PACK_NAME = "ps5-nexus-mirrors-pack-v1.0.0.zip"
PACK_CORE_IDS = ("kstuff-ng", "shadowmountplus", "ftpsrv", "websrv", "ps5debug-ng")
STATS_FILE = "download_stats.json"


def load_packs_config(path=PACKS_FILE):
    if not os.path.isfile(path):
        return None
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def get_repo_info(url):
    match = re.search(r"https?://([^/]+)/([^/]+)/([^/]+)", url)
    if match:
        domain = match.group(1)
        owner = match.group(2)
        repo = match.group(3).rstrip("/")
        if repo.endswith(".git"):
            repo = repo[:-4]
        if repo == "releases":
            parts = url.split("/")
            try:
                idx = parts.index(domain)
                owner = parts[idx + 1]
                repo = parts[idx + 2]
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
        api_url = f"https://{domain}/api/v1/repos/{owner}/{repo}/releases/latest"
        req = urllib.request.Request(api_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req) as response:
            return json.loads(response.read().decode("utf-8"))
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
        req = urllib.request.Request(url, headers={"User-Agent": "PS5-Nexus-Mirrors"})
        with urllib.request.urlopen(req, timeout=60) as response, open(temporary, "wb") as output:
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
        with open(filepath, "rb") as f:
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
    order = [
        "id",
        "name",
        "filename",
        "url",
        "source",
        "source_direct",
        "asset_pattern",
        "extract_file",
        "description",
        "last_update",
        "version",
        "category",
        "checksum",
        "icon_key",
    ]
    new_item = {}
    for key in order:
        if key in item:
            new_item[key] = item[key]
    for key in item:
        if key not in new_item:
            new_item[key] = item[key]
    return new_item


def render_packs_table(payloads, packs_cfg):
    if not packs_cfg or not packs_cfg.get("packs"):
        return ""
    by_id = {p.get("id"): p for p in payloads}
    rows = [
        "| Tier | Pack | Payloads | Autoloaded | Standalone Zip | Autoloader Zip |",
        "| :--- | :--- | :---: | :--- | :--- | :--- |",
    ]
    for pk in packs_cfg["packs"]:
        pid_list = pk.get("payload_ids", [])
        auto_list = pk.get("autoload", [])
        auto_names = [by_id[a["id"]].get("name", a["id"]) if a["id"] in by_id else a["id"] for a in auto_list]
        auto_cell = ", ".join(f"`{n}`" for n in auto_names) if auto_names else "*(Manual launch only)*"

        st_zip = pk.get("standalone_zip")
        al_zip = pk.get("autoloader_zip")
        st_link = f"[{st_zip}]({BASE_URL}/{st_zip})" if st_zip else "&mdash;"
        al_link = f"[{al_zip}]({BASE_URL}/{al_zip})" if al_zip else "&mdash;"
        rows.append(
            f"| **{pk.get('tier', '')}** | **{pk.get('name', pk['id'])}**<br><sub>{pk.get('tagline', '')}</sub> | `{len(pid_list)}` | {auto_cell} | {st_link} | {al_link} |"
        )
    return "\n".join(rows)


def update_readme():
    try:
        payloads = load_catalog()
    except Exception:
        print(f"Error: {JSON_FILE} not found. Cannot update README.")
        return

    table_rows = [
        "| Payload | Version | Description | Last Updated | Source | Download |",
        "| --- | --- | --- | --- | --- | --- |",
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

        table_rows.append(
            f"| **{name}** | `{version}` | {description} | `{last_update}` | [Source]({source}) | [Download]({url}) |"
        )

    table_content = "\n".join(table_rows)
    packs_cfg = load_packs_config()
    packs_content = render_packs_table(payloads, packs_cfg)
    readme_path = "README.md"

    if not os.path.exists(readme_path):
        print(f"Skipping README update: {readme_path} not found.")
        return

    print(f"Updating {readme_path}...")
    with open(readme_path, "r", encoding="utf-8") as f:
        content = f.read()

    if packs_content and "<!-- PACKS_START -->" in content and "<!-- PACKS_END -->" in content:
        pattern = re.compile(r"<!-- PACKS_START -->.*?<!-- PACKS_END -->", re.DOTALL)
        content = pattern.sub(f"<!-- PACKS_START -->\n{packs_content}\n<!-- PACKS_END -->", content)

    start_marker = "<!-- PAYLOADS_START -->"
    end_marker = "<!-- PAYLOADS_END -->"
    if start_marker in content and end_marker in content:
        pattern = re.compile(f"{start_marker}.*?{end_marker}", re.DOTALL)
        content = pattern.sub(f"{start_marker}\n{table_content}\n{end_marker}", content)
    else:
        print("Markers not found in README.md. Appending table at the end.")
        content += f"\n## Available Payloads\n\n{start_marker}\n{table_content}\n{end_marker}\n"

    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(content)


def get_mirror_assets():
    owner = "Edigax"
    repo = "PS5-Nexus-Mirrors"
    try:
        cmd = ["gh", "api", f"repos/{owner}/{repo}/releases/tags/ps5-nexus-mirrors-v1.0.0"]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode == 0:
            release_info = json.loads(result.stdout)
            return {asset["name"] for asset in release_info.get("assets", [])}
    except Exception as e:
        print(f"Error fetching mirror assets: {e}")
    return set()


def _resolve_verified_files(payloads, pids, label="pack"):
    os.makedirs(PAYLOADS_DIR, exist_ok=True)
    by_id = {p.get("id"): p for p in payloads}
    bundled = []
    for pid in pids:
        entry = by_id.get(pid)
        if not entry:
            raise ValueError(f"{label} is missing catalog entry: {pid}")
        filename = entry.get("filename", "")
        if not filename or filename in (".", "..") or "/" in filename or "\\" in filename:
            raise ValueError(f"Unsafe {label} filename: {filename!r}")
        expected = entry.get("checksum", "")
        if not isinstance(expected, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", expected):
            raise ValueError(f"Missing or invalid SHA-256 for {pid}")
        src_path = os.path.join(PAYLOADS_DIR, filename)
        if not os.path.isfile(src_path):
            # Unchanged files are absent on a clean Actions runner. Retrieve the
            # existing mirror asset, not an unpinned newer upstream release.
            if not download_file(f"{BASE_URL}/{filename}", filename):
                raise RuntimeError(f"Cannot complete {label}: {pid}")
        if calculate_checksum(src_path) != expected.lower():
            raise ValueError(f"{label} checksum mismatch: {pid}")
        bundled.append((entry, src_path))
    return bundled


def _atomic_zip_write(zip_filename, files, extra_text_entries=None):
    pack_path = os.path.join(PAYLOADS_DIR, zip_filename)
    temporary = pack_path + ".part"
    try:
        with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for src_path, arcname in files:
                zf.write(src_path, arcname)
            if extra_text_entries:
                for arcname, text in extra_text_entries:
                    zf.writestr(arcname, text)
        os.replace(temporary, pack_path)
    finally:
        if os.path.exists(temporary):
            os.remove(temporary)
    return pack_path


def build_pack_pair(payloads, pack_def):
    """Build standalone zip and/or autoloader zip for a single pack definition."""
    pid = pack_def["id"]
    bundled = _resolve_verified_files(payloads, pack_def["payload_ids"], label=f"Pack '{pid}'")
    by_id = {entry["id"]: entry for entry, _ in bundled}

    built = []
    standalone_zip = pack_def.get("standalone_zip")
    if standalone_zip:
        _atomic_zip_write(
            standalone_zip,
            [(src_path, entry["filename"]) for entry, src_path in bundled],
        )
        built.append(standalone_zip)

    autoloader_zip = pack_def.get("autoloader_zip")
    if autoloader_zip:
        autoload_items = pack_def.get("autoload", [])
        active_ids = [item["id"] for item in autoload_items]
        active_set = set(active_ids)

        lines = [
            f"# PS5 Nexus {pack_def.get('name', pid)} - autoload.txt",
            "# Place nexus_autoloader/ on USB root (/mnt/usb0/) or /data/nexus_autoloader/",
            "",
        ]
        for item in autoload_items:
            entry = by_id[item["id"]]
            lines.append(entry["filename"])
            delay = int(item.get("delay_ms") or 0)
            if delay > 0:
                lines.append(f"!{delay}")

        manual_entries = [entry for entry, _ in bundled if entry["id"] not in active_set]
        if manual_entries:
            lines.append("")
            lines.append("# Manual / alternate payloads (included in folder for PS5 Nexus Manager):")
            for entry in manual_entries:
                lines.append(f"# {entry['filename']}")

        autoload_txt = "\n".join(lines).rstrip() + "\n"
        _atomic_zip_write(
            autoloader_zip,
            [(src_path, f"nexus_autoloader/{entry['filename']}") for entry, src_path in bundled],
            extra_text_entries=[("nexus_autoloader/autoload.txt", autoload_txt)],
        )
        built.append(autoloader_zip)

    print(f"Built {', '.join(built)} ({len(bundled)} verified payloads).")
    return built


def build_nexus_pack(payloads):
    """Legacy single starter-pack builder (kept compatible with unit tests)."""
    bundled = _resolve_verified_files(payloads, PACK_CORE_IDS, label="Starter pack")
    lines = ["# PS5 Nexus Pack - Starter autoload.txt", "# Place nexus_autoloader/ on USB root or /data/nexus_autoloader/", ""]
    for entry, _ in bundled:
        fname = entry["filename"]
        if entry.get("id") in ("kstuff-ng", "shadowmountplus", "ftpsrv"):
            lines.append(fname)
            lines.append("!1000")
        else:
            lines.append("# " + fname)
    pack_path = _atomic_zip_write(
        PACK_NAME,
        [(src_path, f"nexus_autoloader/{entry['filename']}") for entry, src_path in bundled],
        extra_text_entries=[("nexus_autoloader/autoload.txt", "\n".join(lines).rstrip() + "\n")],
    )
    print(f"Built {pack_path} ({len(bundled)} verified essential payloads + autoload.txt).")


def build_all_packs(payloads, packs_path=PACKS_FILE):
    packs_cfg = load_packs_config(packs_path)
    if not packs_cfg or not packs_cfg.get("packs"):
        build_nexus_pack(payloads)
        return
    for pack_def in packs_cfg["packs"]:
        build_pack_pair(payloads, pack_def)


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

            raw_words = re.findall(r"[a-z0-9]+", repo_or_item_name)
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
                prev_name,
            ]
            for exp in expected_names:
                for asset in assets:
                    if asset["name"] == exp:
                        if not asset_pattern or re.search(asset_pattern, asset["name"], re.IGNORECASE):
                            selected_asset = asset
                            break
                if selected_asset:
                    break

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

            if is_zip:
                ext = "elf"
            else:
                ext = original_filename.rsplit(".", 1)[1] if "." in original_filename else "bin"

            new_filename = f"{filename_stem(item)}_{new_version}.{ext}"

            filepath = os.path.join(PAYLOADS_DIR, new_filename)
            needs_download = (
                item.get("version") != new_version
                or item.get("filename") != new_filename
                or item.get("source_direct") != gh_url
                or new_filename not in mirror_assets
            )

            if needs_download:
                print(f"  Update found: {item.get('version', 'none')} -> {new_version}")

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
                        req = urllib.request.Request(gh_url, headers={"User-Agent": "Mozilla/5.0"})
                        with urllib.request.urlopen(req) as response:
                            with open(tmp_path, "wb") as f:
                                f.write(response.read())

                        with zipfile.ZipFile(tmp_path, "r") as z:
                            if not extract_file:
                                elf_files = [f for f in z.namelist() if f.lower().endswith(".elf")]
                                if len(elf_files) == 1:
                                    extract_file = elf_files[0]
                                    print(f"  Auto-detected internal file: {extract_file}")
                                elif len(elf_files) > 1:
                                    print("  Error: Multiple .elf files in zip and no extract_file in JSON.")
                                    os.remove(tmp_path)
                                    continue
                                else:
                                    print("  Error: No .elf files found in zip.")
                                    os.remove(tmp_path)
                                    continue

                            print(f"  Extracting {extract_file} to {new_filename}...")
                            with z.open(extract_file) as source_f, open(filepath, "wb") as target_f:
                                shutil.copyfileobj(source_f, target_f)
                        os.remove(tmp_path)
                        success = True
                    except Exception as e:
                        print(f"  Error processing zip update: {e}")
                        if os.path.exists(tmp_path):
                            os.remove(tmp_path)
                else:
                    success = download_file(gh_url, new_filename)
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
                    print("  Skipping update due to download failure.")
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
    build_all_packs(payloads)
    save_catalog(payloads)

    if updated:
        print(f"\nSuccessfully updated files and sorted {JSON_FILE}")
    else:
        print(f"\nSorted {JSON_FILE} (no new files downloaded).")

    update_readme()


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else None
    update_payloads(target)
