# Experience Core — Public V1–V5

A portable, bilingual skill-reference library and retrieval system assembled from the existing five generations of Experience Core. It runs offline using Python's standard library, with no paid APIs, GPU, third-party dependencies or automatic tool execution.

## What is included

- **V1:** deduplicated NVIDIA skill reference records.
- **V2:** design, media, graphics, engineering and production workflow cards.
- **V3:** business, SEO, commerce, education and operations workflow cards.
- **V4:** cross-industry reference records and locally authored workflow cards.
- **V5:** expanded CAD, Blender, CAE/CAM, BIM, PCB, graphics and motion design references and workflows.
- Unified bilingual search, explicit category and version filters, reference-only prompt output, integrity verification and automated tests.

**Initial public catalog: 1,798 entries — 1,539 pinned external references and 259 original review-only workflow cards, across 81 groups and 41 verified public source repositories.**

| Generation | External references | Local workflow cards | Total |
|---|---:|---:|---:|
| V1 | 593 | 0 | 593 |
| V2 | 0 | 44 | 44 |
| V3 | 0 | 38 | 38 |
| V4 | 765 | 35 | 800 |
| V5 | 181 | 142 | 323 |
| **Total** | **1,539** | **259** | **1,798** |

The current exact counts are in [catalog/manifest.json](catalog/manifest.json). A reference is **not an installed, independently tested or executable skill**. Local cards are guidance requiring review. Upstream references retain public repository, pinned commit, relative path, source hash and recorded license status. They omit third-party bodies and executable content: inspect the linked source and its actual component license before use. Repository-level license metadata does not establish redistribution rights for every component. No upstream code is automatically downloaded or run.

## Quick start

Requires Python 3.9+.

```bash
python experience_core.py stats
python experience_core.py verify
python experience_core.py search "Blender UV PBR" --group blender-shading --limit 8
python experience_core.py search "luyen kim bot" --group materials
python experience_core.py search "AutoCAD DWG layer" --version 5
python experience_core.py prompt "product design" --limit 5
python -m unittest -v test_experience_core
```

## Kiến trúc và hướng dẫn tiếng Việt

- `catalog/v1.json` … `v5.json`: dữ liệu đã lọc theo từng thế hệ.
- `catalog/taxonomy.json`: phân nhóm và từ khóa định tuyến.
- `catalog/manifest.json`: số lượng, SHA-256 và thống kê lọc.
- `experience_core.py`: công cụ tìm kiếm, thống kê, kiểm tra toàn vẹn và xuất ngữ cảnh tham chiếu.
- `test_experience_core.py`: kiểm thử độc lập, không gọi API.

Có thể dùng CLI trực tiếp hoặc gọi `search()` từ chương trình Python để cung cấp nguồn tham chiếu cho một agent. Phải tự xem xét nguồn, giấy phép, quyền sử dụng công cụ và an toàn trước khi thực thi workflow.

## Privacy and scope

This public edition includes only structured catalog metadata referencing public repositories, original review-only workflow cards that passed a privacy screen, a portable adaptation of the retrieval engine, tests and documentation. It excludes credentials, private operational inventories, machine paths/configuration, deployment settings, service integrations, logs, project records, personal data, private Git history and quarantined upstream text or executable artifacts. Existing live deployments are not included or modified.

No project-wide open-source license has been selected. Public visibility is not a blanket license to redistribute the original system or third-party material; upstream projects retain their own terms.
