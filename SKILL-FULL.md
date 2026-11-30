# PPT Canva Skill — Full Single File

Use this file when an AI cannot browse GitHub folders. It contains the skill, gates JSON, and style guide in one document.

**Critical rule:** No deck is final until every audit-manifest item is PASS with specific evidence on the final render. Slide-related PASS evidence must cite slide numbers and concrete observations.

## SKILL.md

---
name: ppt-canva
description: Build editable presentation decks from Canva/PPTX templates with locked tokens, relevant same-type elements, recomposed layouts, and evidence-backed visual QA. Use for PPT, slides, Canva template decks, presentation redesign, and deck audits.
---

# PPT Canva Skill

Build presentation decks from an existing template without letting template leftovers, irrelevant icons, clipped elements, tiny fonts, or cloned layouts slip through.

## Template input

- A Canva account connection is optional. Prefer a local exported template PPTX plus PDF or thumbnails.
- If the user gives only a Canva link and no Canva connector or signed-in session is available, do not block on connecting Canva. Ask for the exported PPTX/PDF, or use a public export when available, then continue from local files.
- Never ask for Canva credentials in chat.

## Template reference search

When no template is supplied, or the current design taste is too flat, search for Canva template references before building. Use `references/template_search.json` for query templates, connector limits, search steps, and scoring criteria. Search the user's Canva designs and brand templates when a Canva connector is available; otherwise search Canva's own template pages through the browser; articles are fallback clues only. Derive the first keyword from the primary subject or audience, not a secondary modifier; time-box the search to one Canva pass, shortlist 3-5 references, then build or ask for a choice without wandering.

## Required workflow

Work in stages. Stop at each approval gate and wait for the user before creative execution continues. The agent may prepare analysis and recommendations, but must not decide creative direction alone.

1. **Template analysis gate:** Analyze the template page by page: tokens, components, layout families, placement patterns, fonts, panels, photo layers, and decorative elements. Report the template style and problematic built-in elements before building.
2. **Topic and content-draft gate:** If no topic is known, ask for the topic with material recommendations. If a topic is known but no complete outline exists, present a content draft (draf materi): slide titles plus core material. Wait for approval or edits.
3. **Element-mode gate:** Ask whether to keep relevant template icons/elements or create new contextual elements. Recommend new contextual elements when template art is generic or off-topic.
4. **Layout-mode gate:** Ask whether the layout should stay close to the template, use light recomposition, or use total recomposition from locked tokens.
5. **Placement and context-element plan:** After the choices above, create the placement map and context-element plan. Extract gates into a per-deck audit manifest with IDs and evidence. Required items include `STAGED-APPROVALS`, `FONT-LOCK`, `RULE-COVERAGE`, `SHAPE-MAP`, `VISUAL-RELEVANCE`, `CONTEXT-ELEMENTS`, `ELEMENT-COMPLETENESS`, `RESIDUAL-TEXT`, `TEXT-FIT`, `FONT-SCALE`, `COLLISION`, and `VISUAL-AUDIT`.
6. **Test-slide gate:** Build and render the riskiest slide first at full size. Show it for approval before building the full deck. Stop and fix on any collision, clipped element, split word, irrelevant visual, or unreadable font.
7. **Full build and audit:** After test-slide approval, build the remaining slides, render the final PDF/PPTX, audit the exact delivered files, and report the audit result before calling the deck final.

Skip a gate only when the user already supplied that decision explicitly or says to build now without staged approvals.

## Layout selection

Use `references/layout_catalog.json` as the layout library index. Choose layouts by content intent, text capacity, and visual evidence type. Never force content into a layout whose slots do not match the content structure. If no catalog layout fits, recompose from locked template tokens and record the new layout candidate.

## Component library

Use `references/component_catalog.json` as the visual component index. Extract backgrounds, panels, photo frames, icons, illustrations, decorations, data displays, and typography pairs from the actual template before inventing replacements. Record source slide, bounding box, style class, and keep/replace/remove decision for every visual component. Replacement quality must match the old element type; flat native shapes fail on illustrated or textured templates.

## Hard gates

- Read `references/tokens_and_gates.json` for machine-readable gates and `references/style_guide.md` for visual QA rules.
- Every icon, photo, chart, logo, background photo layer, freeform image layer, and specific decoration must be inventoried with a keep/replace/remove decision. Specific decorations and photo layers on overlays/backgrounds are not exempt because they match the template style class. Generic building/architecture photos fail unless the topic is architecture or that exact place.
- Replacement elements must match the old element type: illustrated templates need illustrated textured elements, 3D templates need 3D elements, photo templates need photos. Flat native shapes fail on illustrated templates.
- A deck fails `CONTEXT-ELEMENTS` when it only swaps text into generic template art. The cover needs a topic hero element, and content slides need contextual icons/illustrations/photos tied to their concepts, rendered in the template style and fully visible.
- Template-file builds must inventory grouped shapes recursively; residual labels inside groups, placeholder blocks, and text replacements that lose run color/font fail the audit.
- Every visual element must be fully visible: its bounding box stays inside the slide and is not partially covered by panels, text, or shapes above it. Background bleed is the only exception.
- Font lock is mandatory: inventory every template font, extract embedded PPTX fonts when present, install the exact fonts on the render machine, and verify the final PDF font list uses the template fonts. A substitute font render fails unless the user explicitly approves the substitution.
- Body font size must scale to the panel. Wide panels with short text need larger, phone-readable type; inherited template sizes are not automatically correct.
- Manual tables are limited to 4 columns and 5 rows including the header. Split larger tables across slides or convert them to cards/points.
- No deck is final while any manifest item lacks PASS evidence on the final render.
- Body text line spacing below 1.15 fails TEXT-FIT; validator output is mechanical only and never replaces full-size visual audit.
- PASS evidence must be specific, not generic. Slide-related gates must cite slide numbers and concrete observations, such as the longest text checked, a shape ID, a bounding-box result, or the exact element inspected. Generic evidence such as “checked carefully” fails.
- If full-size rendering is unavailable, run geometric checks as an interim audit, but do not mark `TEXT-FIT` or `VISUAL-AUDIT` as PASS. Report the render blocker and request rendered slides/PDF or install a renderer such as LibreOffice plus Poppler.

## Validation

Run the validator when Python is available:

```bash
python skills/ppt-canva/scripts/validate_deck.py deck.pptx --pdf deck.pdf --manifest audit-manifest.json
```

The validator checks out-of-bounds shapes, residual template text in extracted PDF text, and manifest PASS coverage. Visual relevance and same-type element quality still require full-size slide inspection.


## references/tokens_and_gates.json

```json
{
  "name": "Sistem Desain PPT Canva Universal",
  "version": "2.0-two-file",
  "purpose": "Aturan logika keras untuk membuat PPT dari template Canva mana pun tanpa melenceng dari DNA visual template.",
  "companion_files": {
    "style_guide": {
      "path": "style_guide.md",
      "role": "Panduan visual deskriptif: tipografi, grid, komposisi komponen, warna, batas pop-up, dan checklist QA.",
      "load_policy": "Wajib dibaca bersama file ini sebelum membangun slide. Bila ada konflik, tokens_and_gates.json menang untuk logika dan batas keras; style_guide.md menang untuk detail visual yang tidak diatur sebagai batas keras."
    },
    "legacy_source": {
      "path": "desain.json",
      "role": "Sumber arsip versi satu file. Jangan dipakai sebagai acuan utama setelah versi dua file ini aktif."
    }
  },
  "execution_contract": {
    "final_output": "PDF hasil render dari sumber Canva/PPTX yang sama dengan font template terpasang. PPTX/Canva hanya sumber edit.",
    "slide_count_rule": "Jumlah slide mengikuti kebutuhan konten dan outline, bukan kuota halaman template.",
    "hard_stop_rule": "Satu gate gagal berarti berhenti, perbaiki sumbernya, lalu render ulang. Jangan menyatakan selesai dari kode atau asumsi.",
    "verification_rule": "Klaim selesai hanya setelah PDF final dibuka dan setiap halaman diperiksa visual."
  },
  "workflow": [
    "1. Analisis PPT template: baca semua halaman, catat token warna/font, katalog komponen, keluarga layout, dan pola penempatan per slide (posisi judul, foto, panel, ritme jarak).",
    "2. Analisis isi konten: pecah materi per slide, tentukan jenis isi tiap slide (urutan, kategori, perbandingan, data, cerita).",
    "3. Petakan penempatan: cocokkan jenis isi dengan pola penempatan yang dipelajari dari template, buat rencana keluarga layout seluruh deck sebelum membangun.",
    "4. Bangun slide paling berisiko dulu, render, inspeksi visual, revisi, render ulang.",
    "5. Bangun sisa slide mengikuti peta penempatan, jaga keragaman keluarga layout.",
    "6. Audit akhir wajib: peta shape lengkap, audit teks sisa mekanis, audit muat teks per kata, audit visual per slide ukuran penuh, keselamatan tabrakan, keragaman deck, anti-clone, jumlah halaman, teks editable.",
    "7. Kirim PDF + PPTX."
  ],
  "tokens": {
    "template_identity": {
      "design_id": null,
      "title": null,
      "page_count": null,
      "page_size_px": null,
      "style_class": null,
      "extraction_mode": "raw_xml_api | visual_fallback | hybrid",
      "confidence": "high | medium | low"
    },
    "background": {
      "stack": [],
      "base_color": null,
      "texture_or_media": null,
      "shared_background_media": [],
      "rule": "Media yang dipakai bersama banyak slide dianggap background dan tidak boleh diganti foto konteks."
    },
    "geometry": {
      "slide_w": null,
      "slide_h": null,
      "margin_left": null,
      "margin_right": null,
      "margin_top": null,
      "margin_bottom": null,
      "panel": {
        "x": null,
        "y": null,
        "w": null,
        "h": null,
        "radius": null
      },
      "title_zone": {
        "x": null,
        "y": null,
        "w": null,
        "h": null
      },
      "columns": [],
      "dividers": [],
      "safe_zones": []
    },
    "color": {
      "background": null,
      "panel": null,
      "title": null,
      "body": null,
      "accent": null,
      "muted": null,
      "line": null
    },
    "typography": {
      "title_font": null,
      "title_font_ref": null,
      "body_font": null,
      "body_font_ref": null,
      "accent_font": null,
      "title_size_range": null,
      "body_size": null,
      "font_install_status": "installed | substituted_with_evidence | missing",
      "rule": "Nama font saja tidak cukup. Font asli wajib terpasang di mesin render sebelum PDF dibuat."
    },
    "components": {
      "cards": [],
      "photo_frames": [],
      "number_badges": [],
      "tables": [],
      "charts": [],
      "decorations": [],
      "popup_limits_ref": "style_guide.md#7-elemen-pop-up-dan-dekorasi"
    },
    "element_modes": {
      "template_native": "Pakai elemen template apa adanya.",
      "relevant_replacement": "Ganti elemen tidak relevan dengan elemen se-gaya yang mendukung topik.",
      "no_specific_elements": "Hapus elemen spesifik dan pertahankan sistem gaya template saja."
    }
  },
  "gates": {
    "single_turn_confirmation_gate": {
      "replaces": [
        "topic_gate",
        "choice_gate"
      ],
      "rule": "Gabungkan konfirmasi topik/outline dan mode elemen menjadi satu pertanyaan di awal. Agen memberi rekomendasi materi dan rekomendasi mode elemen dalam pesan yang sama, lalu menunggu jawaban sebelum test_slide.",
      "when_user_only_sends_canva_link": "Tanya topik PPT sekaligus beri rekomendasi materi: pilihan topik beserta garis besar isi per bagian. Dalam pesan yang sama, rekomendasikan mode elemen yang paling cocok.",
      "skip_condition": "Lewati pertanyaan hanya bila pengguna sudah memberi topik/outline dan mode elemen atau instruksi lengkap sejak awal, atau eksplisit berkata langsung buat tanpa pilihan.",
      "style_ref": "style_guide.md#2-alur-interaksi-satu-putaran"
    },
    "token_gate": {
      "rule": "Sebelum slide pertama, kunci token template: tumpukan background, geometri panel, warna, font judul/isi atau fontRef, posisi judul, margin, kartu, tabel/grafik, dekorasi, dan batas kolom.",
      "raw_extraction_priority": [
        "Canva API/read-design",
        "XML PPTX: x, y, cx, cy, z-order, fontRef, warna, media rels",
        "thumbnail halaman untuk verifikasi visual"
      ],
      "fallback": {
        "trigger": "Akses XML/API terbatas, koordinat piksel tidak terbaca, z-order tidak jelas, fontRef hilang, atau token penting masih placeholder.",
        "mode": "visual_analysis",
        "procedure": [
          "Ambil screenshot/thumbnail setiap halaman template.",
          "Tandai grid kasar: margin, panel, zona judul, kolom, garis pemisah, bingkai foto, kartu, dan dekorasi.",
          "Ukur proporsi relatif terhadap lebar dan tinggi slide, bukan menebak piksel absolut.",
          "Tulis token hasil fallback dengan confidence medium atau low dan catat bagian yang tidak pasti.",
          "Bandingkan render tes berdampingan dengan thumbnail template asli sebelum lanjut."
        ],
        "hard_rule": "Fallback visual bukan izin mengganti font, warna, background, atau geometri template dengan tebakan generik."
      },
      "fail_condition": "Token penting belum terisi dan fallback visual belum menghasilkan grid yang bisa dipakai.",
      "style_ref": "style_guide.md#3-ekstraksi-token-dan-fallback-visual"
    },
    "content_layout_map": {
      "rule": "Pilih layout dari jenis isi: urutan/langkah memakai nomor atau timeline; perbandingan memakai tabel atau dua kolom; kategori memakai kartu; data memakai tabel/grafik; cerita memakai foto besar dan teks pendek. List angka hanya untuk urutan, peringkat, atau langkah.",
      "style_ref": "style_guide.md#5-pemetaan-isi-ke-layout"
    },
    "layout_invention_gate": {
      "rule": "Template adalah DNA visual: warna, font, margin, radius sudut, panel, dan ritme jarak tetap mengikuti token terkunci. Di dalam batas itu, agen wajib merakit ulang komponen template menjadi grid baru. Cross-slide component mixing diizinkan dan didorong: komponen dari beberapa halaman template berbeda boleh digabung dalam satu slide baru selama token tetap sama. Dilarang bentuk bebas baru yang tidak punya padanan komponen/token di template.",
      "style_ref": "style_guide.md#5-rekomposisi-layout-wajib"
    },
    "added_slide_gate": {
      "rule": "Slide tambahan wajib menduplikat layout terdekat sekeluarga yang sudah dipakai atau layout template yang ritmenya sama. Jangan mengambil layout template lain yang membuat ritme visual deck melenceng."
    },
    "creativity_gate": {
      "rule": "WAJIB rekomposisi layout yang aman. Dilarang memakai halaman template secara utuh hanya dengan mengganti teksnya, kecuali halaman Cover. Agen wajib membongkar komponen template (judul, kartu, bingkai foto, angka, dekorasi) dan merakitnya menjadi komposisi grid baru sesuai alur cerita konten tiap slide. Wajib rekomposisi tidak berarti wajib memindahkan teks secara acak; perpindahan hanya boleh ke zona kosong yang lolos uji irisan dan zona aman.",
      "style_ref": "style_guide.md#5-rekomposisi-layout-wajib"
    },
    "layout_variety_gate": {
      "rule": "Keluarga layout yang sama maksimal 2 slide isi per deck dan tidak berurutan. Daftar angka hanya untuk urutan/langkah sejati, bukan untuk semua kategori.",
      "style_ref": "style_guide.md#5-rekomposisi-layout-wajib"
    },
    "photo_context_gate": {
      "rule": "Setiap foto wajib sesuai isi slide itu sendiri. Foto slide lain tidak boleh dipakai ulang untuk topik berbeda; bila foto konteks belum ada, buat atau cari foto baru sebelum membangun slide."
    },
    "background_media_gate": {
      "rule": "Media yang dipakai bersama oleh banyak slide adalah background template dan dilarang diganti foto konteks. Foto konteks hanya boleh mengganti media yang khusus menjadi bingkai foto pada slide itu."
    },
    "table_gate": {
      "rule": "Bila isi membutuhkan tabel tetapi template tidak punya tabel, buat tabel hanya dari panel/kartu template yang sudah ada, dengan posisi judul dan margin template. Jangan membuat tabel generik di luar geometri template.",
      "manual_table_limits": {
        "max_columns": 4,
        "preferred_columns": "3-4",
        "max_rows": 5,
        "count_header_as_row": true
      },
      "overflow_rule": "Jika data melebihi 4 kolom atau 5 baris, jangan memaksakan tabel manual. Pecah menjadi beberapa slide, atau ubah menjadi layout kartu/poin yang tetap memakai token template.",
      "xml_safety": [
        "Jangan menumpuk terlalu banyak shape kecil untuk meniru tabel besar.",
        "Jaga urutan lapisan: panel tabel di bawah teks, garis di bawah teks, tidak ada shape yang menutup sel.",
        "Render PDF sesudah tabel dibuat; bila sel bergeser atau teks terpotong, sederhanakan tabel atau pecah slide."
      ],
      "style_ref": "style_guide.md#8-tabel-manual"
    },
    "test_slide_gate": {
      "rule": "Bangun dan render 1 slide paling berisiko dulu, yaitu slide rekomposisi dengan foto dan teks paling rapat. Periksa render itu secara visual untuk tabrakan teks-foto, teks tertutup, dan teks keluar zona aman. Bila ada satu saja tabrakan, berhenti, batalkan rekomposisi slide itu, dan perbaiki peta komponen sebelum deck penuh. Dilarang melanjutkan deck penuh dari tes yang gagal.",
      "style_ref": "style_guide.md#9-checklist-qa-final"
    },
    "text_box_overlap_gate": {
      "rule": "Sesudah mengganti teks, periksa kotak teks yang saling tumpang tindih di XML dan render. Kotak isi yang lebarnya menembus kolom sebelah wajib dipersempit ke kolomnya. Judul yang membungkus dua baris wajib dipersingkat atau diberi ruang sebelum isi."
    },
    "placement_collision_gate": {
      "rule": "Uji irisan wajib dihitung, bukan ditebak dari render. Untuk setiap kotak teks judul/isi, hitung irisan bounding box-nya dengan setiap shape non-teks pada slide yang sama: foto, bingkai foto, panel, kartu lain, ikon, dekorasi, batang tepi, dan garis pemisah. Irisan lebih dari 0 = GAGAL, kecuali teks berada di dalam kartu/panel wadahnya sendiri. Teks tidak boleh berada di atas foto, di belakang foto, atau tertutup foto sebagian. Bila ikon/dekorasi template beririsan sesudah teks diganti atau sesudah rekomposisi, geser elemen non-teks itu keluar zona teks atau hapus elemen itu; jangan menggeser teks menembus foto.",
      "style_ref": "style_guide.md#4-grid-dan-geometri"
    },
    "text_safe_zone_gate": {
      "rule": "Setiap kotak teks wajib berada di zona aman kolomnya: tidak menyentuh batang tepi, garis pemisah kolom, panel, foto, bingkai foto, atau dekorasi. Sebelum render, hitung batas kiri-kanan tiap kolom dari elemen template, lalu pasang kotak judul dan isi di dalam batas itu dengan margin. Zona aman dihitung ulang sesudah setiap rekomposisi; zona aman lama tidak berlaku untuk posisi baru. QA gagal bila satu huruf pun terpotong, tertutup garis/elemen, atau menimpa foto.",
      "style_ref": "style_guide.md#4-grid-dan-geometri"
    },
    "qa_gate": {
      "rule": "Satu item QA gagal berarti perbaiki sebelum menyatakan selesai. QA wajib membuka PDF final dan memeriksa setiap halaman satu per satu, termasuk uji irisan teks terhadap foto/panel/dekorasi pada setiap halaman.",
      "style_ref": "style_guide.md#9-checklist-qa-final",
      "anti_template_clone": "Bila susunan koordinat elemen slide isi identik lebih dari 80% dengan halaman bawaan template asli, slide gagal QA karena terlalu kaku dan wajib direkomposisi ULANG dengan cara yang tetap lolos uji irisan dan zona aman. Kegagalan anti-clone tidak boleh diperbaiki dengan menciptakan tabrakan baru.",
      "media_uniqueness_audit": "Sebelum menyatakan selesai, audit mekanis media PPTX: petakan hash tiap gambar konteks ke slide yang memakainya (relasi + r:embed). Satu foto konteks yang muncul di lebih dari satu slide = QA gagal dan wajib diganti foto konteks baru; media background template bersama dikecualikan sesuai background_media_gate. Audit ini wajib jalan walau render terlihat bersih, karena foto berulang lolos dari pemeriksaan visual sekilas (kasus deck Bayi/Pesawat 2026-11-29).",
      "audit_protocol": "Empat audit wajib bersih pada render yang sama dengan file terkirim: (1) peta shape lengkap per peran, (2) audit teks sisa mekanis, (3) audit muat teks per kata, (4) audit visual per slide ukuran penuh. Contact sheet saja tidak cukup; contact sheet hanya untuk keragaman deck."
    },
    "layout_recomposition_gate": {
      "rule": "Setiap slide isi wajib hasil rekomposisi, bukan clone halaman template, TETAPI rekomposisi hanya sah bila lolos uji keselamatan penempatan. Rekomposisi berarti memindahkan GRUP komponen utuh (bingkai foto beserta fotonya, kartu beserta teks di dalamnya, panel beserta isinya) ke zona grid baru yang kosong dan aman. Dilarang memindahkan kotak teks sendirian ke area yang ditempati foto/panel/dekorasi. Sebelum memindah apa pun, agen wajib membuat peta komponen per slide: daftar bounding box (x,y,cx,cy) dan jenis tiap shape (foto, panel, dekorasi, teks, garis). Posisi baru wajib diuji irisan bounding box terhadap semua shape non-teks. Irisan lebih dari 0 dengan foto/panel/dekorasi/garis = rekomposisi gagal dan wajib dibatalkan. Cover boleh mempertahankan komposisi template.",
      "style_ref": "style_guide.md#5-rekomposisi-layout-wajib"
    },
    "visual_reflection_gate": {
      "rule": "Deck hanya boleh dikirim sesudah loop refleksi visual selesai: render diperiksa per halaman, cacat tercatat diperbaiki, render ulang bersih, dan file terkirim terverifikasi sama dengan versi yang direview.",
      "style_ref": "style_guide.md#10-loop-refleksi-visual"
    },
    "native_editability_gate": {
      "rule": "Hasil akhir wajib editable: teks tetap teks, shape tetap shape, tabel/grafik data tetap objek data bila ada. Slide gambar penuh hanya boleh menjadi preview analisis, bukan deliverable akhir.",
      "style_ref": "style_guide.md#10-katalog-komponen-dan-loop-refleksi-visual"
    },
    "capability_matrix_gate": {
      "rule": "Jangan mengklaim fitur Canva, API, MCP, atau ekspor tersedia sebelum terkonfirmasi dari dokumentasi atau hasil uji saat ini. Bila kemampuan tidak tersedia, catat celahnya dan pakai fallback yang disetujui.",
      "style_ref": "style_guide.md#10-katalog-komponen-dan-loop-refleksi-visual"
    },
    "template_distillation_gate": {
      "rule": "PPTX/Canva mentah tidak langsung dipakai sebagai template generate. Distilasi dulu menjadi token, katalog komponen, dan katalog layout yang tervalidasi; jangan menempel struktur Master/Layout baru langsung ke file lama.",
      "style_ref": "style_guide.md#10-katalog-komponen-dan-loop-refleksi-visual"
    },
    "usage_guardrails_gate": {
      "rule": "Aksen terkuat template hanya untuk penanda terpenting pada slide. Warna kategori dan dekorasi tidak boleh bersaing dengan judul, data kunci, atau aksi utama.",
      "style_ref": "style_guide.md#6-tipografi-warna-dan-komponen"
    },
    "deck_diversity_gate": {
      "rule": "Ekspresi diukur di tingkat deck, bukan per slide. Sebelum membangun, agen wajib membuat rencana keluarga layout per slide dan menghitung pemakaiannya. Satu keluarga layout (misalnya daftar angka 1-2-3) maksimal 2 slide isi dalam satu deck dan tidak boleh berurutan lebih dari 1 kali. Slide kategori wajib memakai keluarga berbeda: foto-teks, tiga kolom, kartu, foto lingkaran, timeline, atau perbandingan. QA gagal bila keluarga yang sama mendominasi deck walau tiap slide lolos anti-clone terhadap template.",
      "style_ref": "style_guide.md#5-rekomposisi-layout-wajib"
    },
    "template_analysis_gate": {
      "rule": "Sebelum membangun, agen wajib menganalisis PPT template per halaman dan menuliskan pola penempatannya. Dilarang membangun hanya dari kesan visual umum.",
      "style_ref": "style_guide.md#1-analisis-template-dulu"
    },
    "content_analysis_gate": {
      "rule": "Sesudah analisis template, agen wajib menganalisis isi materi dan menentukan jenis isi tiap slide sebelum memilih layout.",
      "style_ref": "style_guide.md#2-analisis-isi-konten"
    },
    "placement_map_gate": {
      "rule": "Agen wajib membuat peta penempatan per slide dari pola template yang dipelajari, lalu membangun mengikuti peta itu.",
      "style_ref": "style_guide.md#3-peta-penempatan-per-slide"
    },
    "shape_mapping_gate": {
      "rule": "Sebelum mengganti teks, daftar semua shape teks template beserta ID, posisi, ukuran kotak, dan ukuran font. Setiap shape teks wajib punya keputusan: diganti teks topik, dihapus, atau dipertahankan karena bagian topik. Pemetaan berdasarkan urutan kemunculan saja dilarang; pemetaan wajib per peran shape. Shape teks tanpa keputusan = gagal sebelum render.",
      "style_ref": "style_guide.md#11-protokol-audit-wajib-sebelum-kirim"
    },
    "residual_text_audit": {
      "rule": "Sesudah render terakhir, ekstrak seluruh teks final dan cari mekanis teks bawaan template: Lorem ipsum, brand template, nama orang contoh, label generik (Service, Solution, Advantage, Problem), kontak contoh, judul agenda bawaan, dan label chart contoh. Satu temuan = gagal; perbaiki sumbernya lalu render dan audit ulang.",
      "style_ref": "style_guide.md#11-protokol-audit-wajib-sebelum-kirim"
    },
    "text_fit_audit": {
      "rule": "Judul, metrik lingkaran, dan label besar wajib diperiksa kata per kata pada render ukuran penuh. Kata terbelah oleh wrap, judul dua baris menimpa isi, atau caption tertutup kata besar = gagal. Perbaiki dengan mempersingkat teks atau menurunkan ukuran font shape itu.",
      "style_ref": "style_guide.md#11-protokol-audit-wajib-sebelum-kirim"
    },
    "visual_element_relevance_gate": {
      "rule": "Setiap elemen visual non-teks wajib masuk inventaris: ikon, foto, chart, logo brand, dekorasi spesifik. Setiap elemen wajib punya keputusan tertulis: relevan dengan isi slide, diganti elemen se-gaya yang relevan, atau dihapus. Ikon/foto bawaan template yang salah konteks (mis. megafon untuk Multiplayer, grafik naik untuk Streaming, gedung untuk Teknologi) = gagal. Elemen tanpa keputusan = gagal sebelum render. Objek dekorasi spesifik pada overlay/latar (mis. dadu, ceri, tangan, jamur) tetap elemen wajib inventaris; kelas gaya template tidak memberi pengecualian relevansi. Pengganti wajib se-tipe dengan elemen lama: template ilustratif memakai elemen ilustratif bertekstur, bukan shape native flat; relevansi tanpa kesetipean gaya adalah gagal. Inventaris wajib mencakup lapisan foto background dan freeform bergambar; foto gedung/arsitektur generik gagal kecuali topiknya arsitektur atau tempat itu.",
      "style_ref": "style_guide.md#12-solusi-akhir-anti-kelewat"
    },
    "rule_coverage_gate": {
      "rule": "MD/JSON pasif tidak cukup. Sebelum membangun, agen wajib mengekstrak semua gate menjadi manifest audit per deck: ID aturan, pemicu, bukti wajib, dan tindakan bila gagal. Deck hanya boleh dikirim bila setiap item manifest berstatus PASS dengan bukti (inventaris shape, hasil pencarian teks sisa, render per slide). Item tanpa bukti = belum PASS dan pengiriman terblokir.",
      "style_ref": "style_guide.md#12-solusi-akhir-anti-kelewat"
    },
    "font_scale_gate": {
      "rule": "Ukuran font isi wajib diskalakan ke kotak dan panelnya, bukan diwarisi membabi buta dari template. Bila panel lebar tetapi teks pendek, naikkan font isi sampai terbaca nyaman di layar HP dan mengisi panel secara proporsional; bila teks panjang, persingkat teks atau turunkan font hanya sampai tetap terbaca. Audit gagal bila isi terlihat kecil di panel lebar, panel kosong berlebihan, atau teks harus diperbesar manual untuk dibaca.",
      "style_ref": "style_guide.md#13-skala-font-dan-kepadatan-isi"
    },
    "element_completeness_gate": {
      "rule": "Setiap elemen visual wajib utuh terlihat: bounding box berada penuh di dalam slide dan tidak tertutup sebagian oleh panel/teks/shape di atasnya. Elemen yang terpotong tepi slide atau tertutup sebagian adalah gagal, kecuali background bleed yang memang latar penuh. Audit wajib menghitung bbox terhadap tepi slide dan irisan dengan panel/teks.",
      "fail_if": "Ada ikon/dekorasi yang sebagian keluar slide, tertutup panel, atau hanya terlihat sebagian."
    },
    "content_draft_gate": {
      "rule": "Bila topik sudah ada tetapi pengguna belum memberi outline lengkap, sebelum membangun wajib tampilkan draf materi: daftar slide/bagian beserta inti materi tiap slide dalam poin singkat. Minta persetujuan atau perubahan sebelum bangun, kecuali pengguna sudah memberi outline lengkap atau berkata eksplisit bangun/gas sekarang.",
      "format": "Slide 1: Judul — inti materi; Slide 2: ... — inti materi; dst.",
      "fail_if": "Deck dibangun dari topik saja tanpa daftar materi dan inti materi yang ditunjukkan ke pengguna."
    },
    "context_element_gate": {
      "rule": "Setiap deck wajib punya rencana elemen konteks per slide. Cover wajib elemen hero topik; slide isi wajib ikon/ilustrasi/foto yang membuat konsepnya dikenali. Bila template hanya punya stok generik, buat atau cari elemen se-tipe (raster transparan untuk template ilustratif, foto untuk template foto, render 3D untuk template 3D), pasang di zona aman, dan buktikan di manifest CONTEXT-ELEMENTS. Menghapus elemen tak relevan saja tidak cukup bila slide masih tanpa elemen topik.",
      "fail_if": "Deck hanya mengganti teks pada stok generik template tanpa elemen visual spesifik topik."
    },
    "element_mode_gate": {
      "rule": "Sebelum membangun, konfirmasi awal wajib memberi opsi ikon/elemen kepada pengguna: pertahankan ikon/elemen template yang relevan, atau buat elemen konteks baru. Opsi ini digabung dengan konfirmasi topik/draf materi. Bila elemen template generik atau tidak nyambung topik, rekomendasi wajib buat elemen konteks baru.",
      "fail_if": "Deck dibangun tanpa pilihan mode ikon/elemen dari pengguna padahal mode itu belum ditentukan."
    },
    "staged_approval_gate": {
      "rule": "Kerja PPT wajib bertahap dan berhenti di gerbang persetujuan: analisis template, topik/draf materi, mode ikon/elemen, mode layout, slide tes, lalu bangun penuh dan audit. Agen boleh menyiapkan analisis/rekomendasi, tetapi keputusan kreatif tidak diambil sendiri. Gerbang dilewati hanya bila pengguna sudah memberi keputusan itu eksplisit atau menyuruh bangun sekarang tanpa tahap.",
      "fail_if": "Deck dibangun penuh sebelum persetujuan tahap yang belum ditentukan pengguna."
    },
    "font_lock_gate": {
      "rule": "Sebelum render, inventaris semua font template. Bila PPTX memuat font tertanam, ekstrak dan pasang font persis itu di mesin render. Verifikasi daftar font PDF final memakai font template. Render dengan font pengganti gagal kecuali pengguna menyetujui substitusi secara eksplisit.",
      "fail_if": "PDF final memakai font pengganti seperti Inter/Arial/Calibri padahal font template tersedia atau tertanam."
    }
  },
  "cross_reference_policy": {
    "from_tokens_to_style": "Setiap gate yang punya style_ref wajib membuka bagian style_guide.md itu sebelum eksekusi slide terkait.",
    "from_style_to_tokens": "Setiap aturan visual di style_guide.md yang menyebut gate id wajib tunduk pada batas keras di file ini.",
    "popup_detail_anchor": "Batas pop-up detail ada di style_guide.md#7-elemen-pop-up-dan-dekorasi dan dirujuk oleh tokens.components.popup_limits_ref serta placement_collision_gate."
  },
  "gate_hierarchy": {
    "rule": "Urutan prioritas gate bersifat mutlak. Gate keselamatan penempatan mengalahkan gate kreativitas. Anti-Template-Clone tidak pernah membenarkan tabrakan teks dengan foto/panel/dekorasi.",
    "priority_order": [
      "text_safe_zone_gate",
      "placement_collision_gate",
      "text_box_overlap_gate",
      "background_media_gate",
      "token_gate",
      "test_slide_gate",
      "layout_recomposition_gate",
      "creativity_gate",
      "qa_gate.anti_template_clone"
    ],
    "conflict_resolution": "Bila rekomposisi membuat teks beririsan dengan foto, panel, garis pemisah, batang tepi, atau dekorasi, rekomposisi itu batal. Agen wajib memilih rekomposisi lain yang lolos uji irisan, atau mempertahankan zona aman asli dan mengubah ritme lewat cara lain yang aman."
  },
  "adopted_patterns": {
    "selection_rule": "Adopsi mekanisme terbaik saja, bukan seluruh repo. Pola yang bertabrakan dengan gate keselamatan penempatan, editabilitas teks, atau token lock ditolak.",
    "sources": [
      {
        "repo": "hugohe3/ppt-master",
        "adopted": [
          "Routing eksplisit: generate baru, isi template PPTX yang ada, buat template reusable (brand/style/layout/deck), dan enhance deck jadi adalah rute berbeda dengan kontrak preservasi masing-masing.",
          "Native editability: hasil wajib objek PowerPoint asli yang bisa diedit (shape, teks, tabel/grafik data), bukan gambar rata.",
          "Pemisahan Brand/Style/Layout/Deck sebagai lapisan sistem desain.",
          "Argumen/struktur dulu, desain per halaman kemudian."
        ]
      },
      {
        "repo": "icip-cas/PPTAgent + DeepPresenter",
        "adopted": [
          "Dua tahap edit-based: analisis presentasi referensi untuk mengekstrak tipe fungsional slide dan skema konten, lalu susun outline dan aksi edit iteratif dari slide referensi terpilih.",
          "Environment-grounded reflection: koreksi berdasarkan render slide nyata, bukan refleksi internal.",
          "Evaluasi tiga dimensi: Content, Design, Coherence.",
          "Delivery strict: file terkirim diverifikasi sama dengan versi yang direview; review slides lalu review deck."
        ]
      },
      {
        "repo": "canva-sdks/canva-developer-agent-kit",
        "adopted": [
          "Capability matrix gate: jangan mengklaim kemampuan Canva/API tersedia sebelum terkonfirmasi dokumentasi/matrik kemampuan saat ini.",
          "Pilih integrasi paling sederhana yang memenuhi kebutuhan; bedakan lapisan interaksi agen dan lapisan integrasi produk.",
          "Recipes sebagai pola workflow konkret dengan input terstruktur."
        ]
      },
      {
        "repo": "presenton/presenton",
        "adopted": [
          "Template kustom dapat dibuat dari PPTX yang sudah ada; layout katalog eksplisit dan ekspor PPTX/PDF tetap editable.",
          "Preview layout sebelum generate penuh."
        ]
      },
      {
        "repo": "JuneYaooo/gpt-image2-ppt-skills",
        "adopted": [
          "Render template menjadi gambar per halaman untuk analisis gaya sebelum generate.",
          "Preview satu slide dulu sebelum deck penuh agar koreksi gaya murah."
        ],
        "rejected": "Mode bawaan slide gambar penuh ditolak karena teks tidak editable dan angka/tabel rawan salah."
      },
      {
        "repo": "hugohe3/ppt-master AGENTS.md",
        "adopted": [
          "Titik masuk wajib: baca aturan induk sebelum tugas PPT.",
          "Pilih tepat satu jenis template reusable: brand, style, layout, atau deck.",
          "PPTX mentah tidak langsung menjadi template generate; distilasi dulu menjadi workspace template.",
          "Dilarang menempel struktur Master/Layout langsung ke PPTX/SVG lama.",
          "Pemeriksa kualitas final dan ekspor serial; rekonstruksi gambar tidak boleh memakai kulit screenshot satu slide penuh.",
          "Satu pemilik untuk setiap aturan lintas file agar tidak ada aturan ganda yang konflik."
        ]
      },
      {
        "repo": "nexu-io/open-design Canva DESIGN.md",
        "adopted": [
          "Struktur token eksplisit: warna, skala tipografi berbobot, spasi berbasis kelipatan tetap, radius, border, dan bayangan dicatat sebagai token.",
          "Usage guardrails: warna/aksen utama hanya untuk penanda terpenting, warna kategori tidak bersaing dengan aksi utama.",
          "Spesifikasi komponen per jenis (kartu, chip, tombol, input) agar rakitan konsisten."
        ],
        "rejected": "Warna gradien ungu-biru dan font Canva Sans dari file itu tidak diadopsi sebagai token deck, karena token deck wajib berasal dari template aktif pengguna."
      }
    ],
    "rejected": "Generator bebas tanpa token lock, slide gambar penuh sebagai hasil akhir, klaim kemampuan API tanpa verifikasi, dan rekomposisi acak tanpa uji irisan."
  },
  "design_system_layers": {
    "brand_tokens": "Warna, font judul/isi, logo/ikon gaya, dan suara visual dari template aktif. Terkunci sebelum slide pertama.",
    "style_tokens": "Nilai visual bawaan: panel, radius sudut, bayangan, ritme jarak, hierarki judul-isi, dan kosakata peran halaman.",
    "layout_catalog": "Struktur netral yang boleh dipakai ulang: cover, foto-kiri teks-kanan, foto-kanan teks-kiri, dua kolom, tiga kolom horizontal, asimetris 7+5, timeline, statistik, tabel kecil, foto besar teks pendek, penutup.",
    "deck_family": "Keluarga prototipe berulang untuk deck ini: layout yang sudah lolos tes slide menjadi acuan slide tambahan sekeluarga."
  },
  "component_catalog_contract": {
    "rule": "Sebelum membangun deck, agen wajib menyusun katalog komponen dari template aktif. Setiap komponen dicatat sebagai blok bangunan dengan peran, bounding box asal, zona aman, dan kombinasi yang diizinkan. Slide baru hanya boleh dirakit dari komponen katalog ini.",
    "component_fields": [
      "id",
      "role (judul|isi|kartu|bingkai_foto|angka|panel|dekorasi|garis)",
      "source_page",
      "bbox (x,y,cx,cy)",
      "safe_zone",
      "allowed_moves",
      "forbidden_overlaps"
    ],
    "composition_rule": "Kombinasi bebas diizinkan antar komponen katalog, termasuk cross-slide mixing, selama token brand/style tetap terkunci dan hasil rakitan lolos uji irisan bounding box serta zona aman."
  },
  "visual_reflection_loop": {
    "rule": "Refleksi wajib berbasis artefak render, bukan ingatan internal. Agen tidak boleh menyatakan slide benar hanya dari XML atau niat layout.",
    "steps": [
      "Render slide tes dan deck menjadi PDF/gambar.",
      "Inspeksi setiap gambar slide satu per satu.",
      "Catat cacat per slide: tabrakan teks-foto, teks terpotong, ruang kosong berlebih, elemen tidak relevan, font fallback.",
      "Revisi terarah hanya pada cacat yang tercatat.",
      "Render ulang dan inspeksi lagi sampai bersih.",
      "Verifikasi file PDF/PPTX terkirim adalah versi yang sama dengan yang direview."
    ],
    "stop_rule": "Satu cacat tabrakan yang belum terperbaiki menghentikan pengiriman deck."
  },
  "route_contract": {
    "rule": "Tentukan rute sebelum bekerja dan patuhi kontrak preservasinya.",
    "routes": {
      "generate_from_template": "Template Canva aktif adalah sumber DNA; ekstrak token dan katalog komponen, lalu rakit deck baru yang editable.",
      "fill_existing_pptx": "Isi PPTX yang ada dengan konten baru sambil mempertahankan desain dan halaman yang tidak diubah.",
      "create_reusable_template": "Distilasi brand/style/layout/deck reusable dari referensi tanpa mengubah file referensi di tempat.",
      "enhance_finished_deck": "Tambahkan perbaikan pada deck jadi tanpa merusak struktur yang sudah lolos QA."
    }
  },
  "reference_analysis_contract": {
    "rule": "Analisis referensi wajib menghasilkan tipe fungsional tiap slide (cover, definisi, proses, perbandingan, data, cerita, penutup) dan skema kontennya (judul, isi, bukti/data, visual) sebelum outline dibangun.",
    "evaluation_dimensions": [
      "Content: isi benar, lengkap, tidak mengarang data.",
      "Design: token, grid, zona aman, dan uji irisan lolos.",
      "Coherence: alur antar-slide nyambung dan ritme layout tidak monoton."
    ]
  },
  "audit_manifest_contract": {
    "principle": "Aturan tidak boleh hanya dibaca; aturan wajib diubah menjadi checklist yang memblokir pengiriman.",
    "required_evidence": [
      "inventaris shape teks per peran",
      "inventaris elemen visual per slide beserta keputusan relevansi",
      "hasil pencarian teks sisa = 0 temuan",
      "render PDF final",
      "gambar tiap slide ukuran penuh",
      "daftar cacat per slide dan status perbaikannya"
    ],
    "blocking_rule": "Satu item manifest belum PASS atau tanpa bukti berarti deck tidak boleh dinyatakan selesai dan tidak boleh dikirim sebagai final.",
    "manifest_items": [
      {
        "id": "RULE-COVERAGE",
        "check": "Semua gate relevan diekstrak ke manifest sebelum bangun",
        "evidence": "manifest per deck"
      },
      {
        "id": "SHAPE-MAP",
        "check": "Semua shape teks terpetakan per peran",
        "evidence": "inventaris shape"
      },
      {
        "id": "VISUAL-RELEVANCE",
        "check": "Semua ikon/foto/chart relevan, diganti, atau dihapus",
        "evidence": "inventaris elemen visual"
      },
      {
        "id": "RESIDUAL-TEXT",
        "check": "Pencarian teks sisa template = 0",
        "evidence": "hasil ekstraksi teks final"
      },
      {
        "id": "TEXT-FIT",
        "check": "Tidak ada kata terbelah atau judul menimpa isi",
        "evidence": "render ukuran penuh"
      },
      {
        "id": "VISUAL-AUDIT",
        "check": "Tiap slide diperiksa ukuran penuh satu per satu",
        "evidence": "gambar per slide + daftar cacat"
      },
      {
        "id": "FONT-SCALE",
        "check": "Font isi proporsional terhadap panel dan terbaca di HP",
        "evidence": "render ukuran penuh tiap slide isi"
      }
    ]
  }
}
```

## references/style_guide.md

# Style Guide PPT Canva Universal

Dokumen ini adalah pasangan visual dari `tokens_and_gates.json`. File JSON mengatur logika keras, workflow, token, dan gate. Dokumen ini mengatur detail visual: tipografi, grid, komposisi komponen, warna, batas pop-up, tabel manual, dan checklist QA.

Bila ada konflik: `tokens_and_gates.json` menang untuk batas keras dan urutan kerja. Dokumen ini menang untuk detail visual yang tidak dijadikan batas keras di JSON.

## 1. Prinsip visual

Template adalah DNA visual sekaligus batas geometri. Pertahankan tumpukan background, panel, warna, font, ritme jarak, bingkai foto, kartu, dan dekorasi template. Layout baru hanya merakit ulang elemen yang sudah ada di template.

Jangan menyederhanakan background menjadi satu warna dominan bila template memakai tekstur, grid, gradasi, foto, atau panel berlapis. Render final wajib dibandingkan berdampingan dengan thumbnail template asli.

## 2. Alur interaksi satu putaran

Gate terkait: `single_turn_confirmation_gate`.

Bila pengguna hanya mengirim link Canva, agen bertanya satu kali di awal:

- topik PPT yang ingin dibuat;
- rekomendasi materi: pilihan topik beserta garis besar isi per bagian;
- rekomendasi mode elemen: template apa adanya, ganti elemen relevan, atau tanpa elemen spesifik.

Sesudah jawaban diterima, agen langsung masuk ke kunci token dan tes slide. Jangan memecah konfirmasi topik dan mode elemen menjadi dua putaran tanya-jawab, kecuali pengguna sudah memberi instruksi lengkap sejak awal.

## 3. Ekstraksi token dan fallback visual

Gate terkait: `token_gate`.

Urutan ekstraksi utama:

1. Baca desain Canva dan ekspor PPTX bila tersedia.
2. Ekstrak token dari XML: posisi `x, y`, ukuran `cx, cy`, z-order, `fontRef`, warna, media, dan relasi slide.
3. Ambil thumbnail halaman untuk verifikasi visual.

Fallback visual dipakai bila XML/API terbatas atau koordinat tidak terbaca sempurna:

1. Gunakan screenshot/thumbnail template sebagai acuan grid.
2. Tandai margin, panel, zona judul, kolom, garis pemisah, bingkai foto, kartu, dan dekorasi.
3. Ukur proporsi relatif terhadap lebar dan tinggi slide.
4. Catat token dengan tingkat keyakinan `medium` atau `low` untuk bagian yang tidak pasti.
5. Bandingkan render tes dengan thumbnail asli sebelum membangun deck penuh.

Fallback visual tidak boleh menjadi alasan mengganti font template dengan Arial, Calibri, atau font generik lain.

## 4. Grid dan geometri

Gate terkait: `layout_invention_gate`, `text_safe_zone_gate`.

- Kunci margin kiri, kanan, atas, dan bawah dari template.
- Kunci posisi dan ukuran panel utama, termasuk radius sudut dan bayangan bila ada.
- Kunci zona judul dan zona isi untuk setiap keluarga layout.
- Hitung batas kolom dari batang tepi, garis pemisah, panel, dan bingkai foto.
- Kotak teks judul dan isi harus berada di dalam zona aman kolomnya.
- Teks tidak boleh menyentuh batang tepi, garis pemisah, panel, foto, bingkai foto, ikon, atau dekorasi.
- Uji irisan wajib dihitung dari bounding box, bukan ditebak. Setiap kotak teks diuji terhadap setiap shape non-teks pada slide yang sama. Irisan lebih dari 0 dengan foto/panel/dekorasi/garis berarti gagal, kecuali teks berada di dalam kartu atau panel wadahnya sendiri.
- Teks tidak boleh berada di atas foto, di belakang foto, atau tertutup foto sebagian.
- Bila kotak teks bawaan template terlalu lebar dan menembus kolom sebelah, persempit kotak itu ke batas kolomnya.
- Judul yang membungkus dua baris harus diberi ruang vertikal cukup atau dipersingkat.

## 5. Rekomposisi layout wajib

Gate terkait: `content_layout_map`, `creativity_gate`, `layout_recomposition_gate`, `layout_variety_gate`, `qa_gate`.

Ekspresi desain berarti mengubah ritme visual antar-slide, bukan menyalin halaman template lalu mengganti teks. Kecuali Cover, setiap slide isi wajib direkomposisi dari komponen template: judul, kartu, bingkai foto, angka, panel, dan dekorasi dibongkar lalu dirakit menjadi grid baru sesuai alur cerita konten.

Cross-slide component mixing diizinkan dan didorong. Contoh: bingkai foto dari halaman 3 template dipadukan dengan gaya kartu dari halaman 7 template, selama warna, font, margin, radius sudut, dan ritme jarak tetap mengikuti token terkunci.

Pola remix yang diharapkan:

- Daftar poin vertikal template dapat diubah menjadi tata letak horizontal 3 kolom.
- Posisi foto bergantian kiri dan kanan antar-slide agar ritme tidak monoton.
- Kartu standar dapat menjadi layout perbandingan asimetris 7+5.
- Urutan atau langkah: nomor, timeline, atau alur bertahap.
- Perbandingan: tabel kecil atau dua kolom.
- Kategori: kartu sejajar.
- Data: tabel kecil atau grafik sederhana dari elemen template.
- Cerita atau contoh: foto besar dan teks pendek.
- Definisi: panel teks utama dengan satu elemen pendukung.

List angka hanya untuk urutan, peringkat, atau langkah. Satu keluarga layout maksimal 2 slide isi per deck dan tidak berurutan. Sebelum membangun, hitung rencana keluarga layout seluruh deck; QA gagal bila satu keluarga mendominasi.

Anti-Template-Clone: bila susunan koordinat elemen slide isi identik lebih dari 80% dengan halaman bawaan template asli, slide gagal QA karena terlalu kaku dan wajib direkomposisi ulang dengan cara yang tetap aman.

Batas keselamatan rekomposisi, mengalahkan anti-clone:

- Rekomposisi memindahkan grup komponen utuh, bukan kotak teks sendirian. Bingkai foto bergerak bersama fotonya; kartu bergerak bersama teks di dalamnya.
- Sebelum memindah, buat peta komponen: bounding box dan jenis tiap shape pada slide itu.
- Posisi baru hanya boleh menempati zona kosong yang lolos uji irisan dan zona aman yang dihitung ulang.
- Bila rekomposisi membuat teks menimpa foto atau tertutup foto, rekomposisi itu batal. Pilih susunan lain atau pertahankan zona aman asli.
- Tes slide paling berisiko wajib dirender dan diperiksa visual. Satu tabrakan saja berarti berhenti dan perbaiki sebelum deck penuh.

## 6. Tipografi, warna, dan komponen

Gate terkait: `token_gate`, `qa_gate`.

### Tipografi

- Pakai font judul dan font isi dari template, termasuk `fontRef` bila terbaca.
- Font asli wajib terpasang di mesin render sebelum PDF dibuat.
- Elemen berulang seperti angka 1, 2, 3 wajib memakai font, ukuran, dan ketebalan yang sama persis.
- Angka atau ikon di dalam lingkaran/kartu wajib terlihat simetris secara optik di tengah wadahnya, bukan hanya kotak teksnya sejajar.
- Bila metrik font membuat glyph terlihat naik atau turun, geser posisi teks sampai terlihat tengah pada render final.

### Warna

- Kunci warna background, panel, judul, isi, aksen, garis, dan teks redup dari template.
- Jangan menambah warna baru yang tidak punya padanan di template.
- Kontras teks terhadap panel harus tetap terbaca pada render PDF.

### Komponen

- Kartu, panel, bingkai foto, badge angka, dan dekorasi mengikuti bentuk template.
- Elemen spesifik yang tidak mendukung isi wajib diganti elemen se-gaya yang relevan atau dihapus.
- Relevansi topik lebih penting daripada mempertahankan elemen bawaan yang salah konteks.
- Foto wajib sesuai isi slide itu sendiri. Jangan memakai ulang foto slide lain untuk topik berbeda.
- Media background yang dipakai bersama banyak slide tidak boleh diganti foto konteks.

## 7. Elemen pop-up dan dekorasi

Gate terkait: `placement_collision_gate`, `photo_context_gate`.

Pop-up boleh menembus tepi panel bila gaya template memang begitu dan komposisi tetap seimbang. Pop-up tidak boleh menutup teks, angka, tabel, grafik, atau membuat area baca sulit dibaca.

Batas keras pop-up:

- Slide isi: maksimal 2 elemen pop-up besar.
- Cover atau penutup: maksimal 3 elemen pop-up besar.
- Lebar pop-up besar: maksimal 32% lebar slide, kecuali gambar utama.
- Tinggi pop-up besar: maksimal 45% tinggi slide, kecuali gambar utama.
- Ikon kecil: maksimal 12% lebar slide.
- Pop-up boleh menembus tepi panel maksimal 25% lebar elemen.
- Zona pop-up hanya tepi panel, sudut slide, atau ruang kosong tanpa teks/data.
- Kotak pop-up, ikon, dan dekorasi tidak boleh beririsan dengan kotak teks.
- Bila ragu relevan atau tidak, kecilkan atau hapus elemen. Jangan menambah elemen hanya untuk mengisi ruang kosong.

Urutan lapisan wajib dicek sesudah ekspor/impor PPTX. Elemen yang seharusnya di belakang kartu tidak boleh muncul di atas teks.

## 8. Tabel manual

Gate terkait: `table_gate`.

Tabel manual hanya dibuat dari panel/kartu template yang sudah ada, dengan posisi judul dan margin template.

Batas tabel manual:

- Maksimal 3-4 kolom.
- Maksimal 5 baris, termasuk baris header.
- Teks sel harus pendek dan tidak membungkus berlebihan.
- Panel tabel berada di bawah teks; garis berada di bawah teks; tidak ada shape yang menutup sel.

Jika data melebihi batas:

1. Pecah menjadi beberapa slide, atau
2. Ubah menjadi layout kartu/poin yang tetap memakai token template.

Jangan memaksakan tabel besar dari banyak shape kecil karena rawan merusak struktur XML dan membuat PDF bergeser.

## 9. Checklist QA final

Gate terkait: `qa_gate`, `test_slide_gate`, `text_box_overlap_gate`, `placement_collision_gate`, `text_safe_zone_gate`.

Sebelum menyatakan selesai, periksa setiap halaman PDF final satu per satu:

- Background sama kelasnya dengan template asli.
- Panel utama tetap ada dan tidak berubah bentuk.
- Font judul dan isi sesuai template dan terpasang saat render.
- Judul tidak tertutup elemen.
- Teks isi tidak terpotong, tidak tertutup garis, ikon, atau dekorasi.
- Kotak teks tidak menembus kolom sebelah.
- Angka berulang konsisten font, ukuran, ketebalan, dan simetri optiknya.
- Foto sesuai konteks slide.
- Elemen spesifik relevan dengan topik atau sudah dihapus.
- Pop-up memenuhi batas jumlah, ukuran, zona, dan jarak dari teks.
- Tabel manual tidak melebihi 4 kolom dan 5 baris.
- Jumlah slide sesuai outline konten, bukan kuota template.
- Tidak ada Lorem ipsum, teks contoh template, atau ruang kosong berlebihan.
- Urutan lapisan benar sesudah ekspor/impor.
- File akhir adalah PDF hasil render terverifikasi; PPTX/Canva hanya sumber edit.

Satu item gagal berarti perbaiki lalu render ulang. Jangan mengirim deck sebagai selesai bila masih ada cacat visual yang diketahui.

## 11. Protokol audit wajib sebelum kirim

Audit bukan sekadar melihat contact sheet. Jalankan empat audit ini sesudah render terakhir, dan ulangi sesudah setiap perbaikan:

1. **Audit peta shape.** Daftar semua shape teks template beserta ID, posisi, ukuran kotak, dan ukuran font. Setiap shape teks wajib punya keputusan tertulis: diganti teks topik, dihapus, atau dipertahankan karena memang bagian topik. Pemetaan berdasarkan urutan kemunculan saja dilarang; pemetaan wajib per peran shape (judul, label, isi, metrik, brand, kontak).
2. **Audit teks sisa.** Ekstrak seluruh teks PDF/PPTX final lalu cari teks bawaan template: Lorem ipsum, nama brand template, nama orang contoh, label generik (Service, Solution, Advantage, Problem), kontak contoh, dan judul agenda bawaan. Satu temuan saja = gagal. Audit ini wajib mekanis (pencarian teks), bukan hanya visual.
3. **Audit muat teks.** Untuk judul, metrik lingkaran, dan label besar, periksa kata per kata pada render ukuran penuh: tidak ada kata terbelah (mis. "Duni/a", "Terim/a"), tidak ada judul dua baris yang menimpa isi di bawahnya, dan caption tidak tertutup kata besar. Bila kata tidak muat, persingkat teks atau turunkan ukuran font shape itu; jangan biarkan wrap memecah kata.
4. **Audit visual per slide ukuran penuh.** Buka tiap slide sebagai gambar ukuran penuh satu per satu, bukan hanya contact sheet. Contact sheet hanya untuk melihat keragaman deck. Catat cacat per slide, perbaiki, render ulang, lalu audit ulang slide yang berubah dan slide tetangganya.

Deck hanya boleh dikirim bila keempat audit bersih pada render yang sama dengan file yang dikirim.

## 12. Solusi akhir anti-kelewat

MD pasif tidak cukup, karena agen bisa membaca sebagian lalu tetap membangun. Solusi akhirnya: aturan wajib diubah menjadi **manifest audit per deck** sebelum membangun.

1. Ekstrak semua gate relevan menjadi item manifest ber-ID: `RULE-COVERAGE`, `SHAPE-MAP`, `VISUAL-RELEVANCE`, `ELEMENT-COMPLETENESS`, `RESIDUAL-TEXT`, `TEXT-FIT`, `VISUAL-AUDIT`. `ELEMENT-COMPLETENESS` gagal bila ikon/dekorasi terpotong tepi slide atau tertutup sebagian panel/teks; auditnya wajib menghitung bounding box terhadap tepi slide dan irisan panel/teks, bukan hanya melihat sekilas.
2. Setiap item wajib punya bukti, bukan klaim: inventaris shape, inventaris elemen visual, hasil pencarian teks sisa, render PDF final, dan gambar tiap slide ukuran penuh.
3. Inventaris elemen visual wajib mencakup ikon, foto, chart, logo brand, dan dekorasi spesifik. Objek dekorasi pada overlay/latar (mis. dadu, ceri, tangan, jamur) tetap wajib inventaris; kelas gaya template tidak memberi pengecualian relevansi. Setiap elemen wajib diputuskan: relevan, diganti elemen se-gaya yang relevan, atau dihapus. Ikon bawaan yang salah konteks adalah gagal, walau teksnya sudah benar. Pengganti wajib se-tipe dengan elemen lama: template ilustratif memakai elemen ilustratif bertekstur, bukan shape native flat; relevansi tanpa kesetipean gaya adalah gagal.
4. Pengiriman terblokir bila satu item manifest belum PASS atau buktinya tidak ada. Agen dilarang menyatakan selesai dari ingatan bahwa aturan "sudah dibaca".
5. Sesudah perbaikan, audit diulang pada render baru. Bukti lama tidak berlaku untuk file baru.

## 13. Skala font dan kepadatan isi

Ukuran font isi tidak boleh diwarisi membabi buta dari template. Template sering memakai font kecil untuk teks contoh panjang; isi final yang pendek wajib diskalakan naik sampai terbaca nyaman di layar HP dan mengisi panel secara proporsional.

- Panel lebar dengan teks pendek: naikkan font isi, jangan biarkan teks kecil di ruang kosong besar.
- Teks panjang: persingkat dulu; turunkan font hanya sampai tetap terbaca.
- Audit `FONT-SCALE` gagal bila isi terlihat kecil di panel lebar, panel kosong berlebihan, atau pembaca harus memperbesar manual untuk membaca isi.

## 10. Katalog komponen dan loop refleksi visual

Pola adopsi terbaik: pisahkan token brand/style yang terkunci dari katalog komponen yang boleh dikombinasikan. Sebelum membangun deck, catat setiap komponen template sebagai blok bangunan: peran, halaman asal, bounding box, zona aman, gerakan yang diizinkan, dan tumpang tindih yang dilarang. Slide baru dirakit hanya dari katalog ini, termasuk campuran lintas halaman, selama token tetap sama dan uji irisan lolos.

Loop refleksi visual wajib berbasis render:

1. Render slide tes dan deck menjadi PDF/gambar.
2. Inspeksi setiap gambar slide satu per satu.
3. Catat cacat per slide: tabrakan teks-foto, teks terpotong, ruang kosong berlebih, elemen tidak relevan, font fallback.
4. Revisi terarah hanya pada cacat yang tercatat.
5. Render ulang dan inspeksi lagi sampai bersih.
6. Verifikasi file terkirim sama dengan versi yang direview.

Satu cacat tabrakan yang belum terperbaiki menghentikan pengiriman deck.


## Urutan kerja wajib

### 1. Analisis template dulu
Baca semua halaman PPT template. Catat warna, font, komponen, keluarga layout, dan pola penempatan tiap slide: posisi judul, foto, panel, dan ritme jaraknya.

### 2. Draf materi dan analisis isi konten
Bila topik sudah ada tetapi outline belum lengkap, tampilkan dulu draf materi ke pengguna: daftar slide/bagian beserta inti materi tiap slide dalam poin singkat. Minta persetujuan atau perubahan sebelum membangun, kecuali pengguna sudah memberi outline lengkap atau berkata eksplisit bangun/gas sekarang. Sesudah outline disetujui, pecah materi per slide dan tentukan jenis isi tiap slide: urutan, kategori, perbandingan, data, atau cerita.

### 3. Peta penempatan per slide
Cocokkan jenis isi dengan pola penempatan yang dipelajari dari template. Buat peta penempatan seluruh deck sebelum membangun, lalu ikuti peta itu.


## Elemen konteks wajib

Cover wajib punya elemen hero topik yang langsung dikenali. Slide isi wajib punya ikon, ilustrasi, foto, atau simbol yang terikat pada konsep slide itu. Bila template hanya menyediakan stok generik, buat elemen se-tipe dan se-gaya, misalnya raster transparan bertekstur untuk template ilustratif. Elemen konteks harus utuh terlihat, tidak menutup teks, dan tercatat di manifest `CONTEXT-ELEMENTS`.


## Opsi ikon/elemen sebelum bangun

Konfirmasi awal wajib menanyakan mode ikon/elemen: pertahankan ikon/elemen template yang relevan, atau buat elemen konteks baru. Bila template generik atau elemennya tidak nyambung topik, rekomendasikan elemen konteks baru.


## Kerja bertahap dengan persetujuan

Urutan wajib: analisis template → topik/draf materi → mode ikon/elemen → mode layout → slide tes → bangun penuh → audit. Berhenti di tiap gerbang sampai pengguna menyetujui atau mengubah keputusan tahap itu.


## Font lock wajib

Nama font di PPTX saja tidak cukup. Font template asli wajib terpasang di mesin render sebelum PDF dibuat. Bila font tertanam di PPTX, ekstrak dan pakai font itu. Audit PDF final wajib memeriksa daftar font; font pengganti = gagal kecuali pengguna menyetujui substitusi.

## Final reminder

**Critical rule:** No deck is final until every audit-manifest item is PASS with specific evidence on the final render. Slide-related PASS evidence must cite slide numbers and concrete observations.
