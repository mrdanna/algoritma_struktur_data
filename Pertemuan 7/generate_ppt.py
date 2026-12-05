from pptx import Presentation
from pptx.util import Inches, Pt

slides_md = r"""# Sistem Manajemen Keamanan Berbasis Risiko pada Keamanan Jaringan
- Mata Kuliah: Keamanan Jaringan
- Bobot: 3 SKS
- Pertemuan: 1 sesi (150 menit)
- Dosen: [Nama Dosen]

# Capaian Pembelajaran
- Menjelaskan perbedaan compliance-based dan risk-based dalam keamanan jaringan
- Menjelaskan prinsip dan proses ISO 31000:2018
- Menjelaskan penerapan ISO/IEC 27001:2022 dalam ISMS keamanan jaringan
- Mengidentifikasi aset jaringan, ancaman, dan kerentanan
- Menganalisis risiko jaringan menggunakan matriks 5x5
- Memilih kontrol keamanan jaringan yang proporsional terhadap risiko
- Menyusun risk register keamanan jaringan

# Agenda
- Mengapa keamanan jaringan perlu berbasis risiko?
- Fondasi ISO 31000:2018
- ISO/IEC 27001 dan ISMS
- Identifikasi aset jaringan
- Identifikasi ancaman dan kerentanan jaringan
- Analisis dan evaluasi risiko
- Perlakuan risiko dengan kontrol jaringan
- Risk register dan matriks 5x5
- Studi kasus dan latihan

# Masalah Pendekatan Kepatuhan di Keamanan Jaringan
- Firewall ada, tetapi ACL tidak diperbarui
- IDS/IPS aktif, tetapi alert tidak ditindaklanjuti
- VLAN dibuat, tetapi tidak ada segmentasi trafik sensitif
- Password policy ada, tetapi default credential masih dipakai
- Kesimpulan: memenuhi checklist belum tentu aman
- Kontrol jaringan harus dipilih berdasarkan risiko

# Apa Itu Keamanan Jaringan Berbasis Risiko?
- Pendekatan yang mempertimbangkan konteks organisasi, aset jaringan kritis, ancaman, kerentanan, dan dampak bisnis
- Risiko = f(Dampak, Kemungkinan)
- Dampak: gangguan layanan, kebocoran data, kerugian finansial, reputasi
- Kemungkinan: peluang eksploitasi terhadap kerentanan jaringan
- Tujuan: memprioritaskan kontrol jaringan secara proporsional

# Perbandingan Pendekatan
- Compliance-based: fokus memenuhi standar
- Risk-based: fokus mengurangi risiko jaringan nyata
- Compliance-based: prioritas kontrol seragam
- Risk-based: prioritas berdasarkan aset dan ancaman
- Compliance-based: anggaran mengikuti daftar
- Risk-based: anggaran proporsional terhadap risiko
- Contoh: bukan sekadar "harus ada firewall", tetapi rule mana yang paling mengurangi risiko
- Hasil: lulus audit vs risiko jaringan terkendali

# ISO 31000:2018 sebagai Fondasi
- Menyediakan prinsip, kerangka kerja, dan proses manajemen risiko
- Berlaku untuk semua organisasi
- Bukan standar sertifikasi
- Tiga komponen: prinsip, kerangka kerja, proses
- Menjadi fondasi bagi standar risiko sektoral, termasuk keamanan informasi dan jaringan

# Prinsip ISO 31000:2018
- Menciptakan dan melindungi nilai
- Bagian integral dari semua proses
- Bagian dari pengambilan keputusan
- Menangani ketidakpastian secara eksplisit
- Sistematis, terstruktur, tepat waktu
- Berbasis informasi terbaik
- Disesuaikan dengan konteks organisasi
- Mempertimbangkan faktor manusia dan budaya
- Transparan dan inklusif
- Dinamis, iteratif, responsif
- Memungkinkan perbaikan berkelanjutan

# Proses Manajemen Risiko ISO 31000
- 1. Penetapan konteks
- 2. Identifikasi risiko
- 3. Analisis risiko
- 4. Evaluasi risiko
- 5. Perlakuan risiko
- Sepanjang proses: komunikasi dan konsultasi
- Sepanjang proses: pemantauan dan review
- Proses bersifat iteratif, bukan sekali jadi

# ISO/IEC 27001:2022 dan ISMS
- ISMS = Information Security Management System
- Siklus PDCA
- Plan: kebijakan keamanan jaringan, ruang lingkup, metodologi risiko
- Do: implementasi kontrol jaringan
- Check: monitoring, logging, audit
- Act: perbaikan berkelanjutan
- ISO 27001 tidak meminta kontrol jaringan seragam
- Organisasi wajib menilai risiko dan memilih kontrol yang tepat

# Klausul 6.1.2 ISO 27001 dan Relevansinya di Jaringan
- Menetapkan kriteria risiko
- Menghasilkan hasil konsisten, valid, dan dapat dibandingkan
- Mengidentifikasi risiko terhadap CIA: Confidentiality, Integrity, Availability
- Menunjuk risk owner
- Contoh konteks jaringan: risiko ketersediaan jaringan
- Contoh konteks jaringan: risiko kebocoran data saat transmisi
- Contoh konteks jaringan: risiko integritas konfigurasi perangkat
- Penilaian risiko harus terdokumentasi dan auditabel

# Hubungan Standar
- ISO 31000:2018: fondasi prinsip dan proses risiko
- ISO/IEC 27001:2022: persyaratan ISMS berbasis risiko
- ISO/IEC 27005:2022: panduan teknis penilaian risiko
- ISO/IEC 27002:2022: katalog kontrol keamanan, termasuk kontrol jaringan
- NIST CSF: identifikasi, proteksi, deteksi, respons, pemulihan

# Langkah 1: Identifikasi Aset Jaringan
- Router, switch, firewall
- Server, endpoint, perangkat mobile
- Access point, VPN gateway
- Media transmisi dan jalur koneksi
- Data dalam transit
- Akun, kredensial, dan konfigurasi
- Layanan cloud dan pihak ketiga
- Valuasi: dampak bisnis, downtime, kerugian finansial, sanksi regulasi, reputasi

# Langkah 2: Identifikasi Ancaman Jaringan
- DDoS
- MITM / sniffing
- Spoofing
- Malware dan lateral movement
- Insider threat
- Serangan terhadap VPN dan remote access
- Salah konfigurasi firewall/switch
- Kredensial default
- Patch tidak diterapkan
- Ancaman fisik: kabel terputus, pemadaman listrik, banjir, kebakaran

# Langkah 3: Identifikasi Kerentanan Jaringan
- Firmware perangkat tidak diperbarui
- Default credential
- Port terbuka tidak diperlukan
- ACL firewall terlalu permisif
- Jaringan flat / tanpa segmentasi
- Protokol tidak terenkripsi: Telnet, HTTP, FTP
- Tidak ada monitoring dan logging
- Tidak ada NAC
- Konfigurasi backup tidak aman
- Metode: vulnerability scanning, penetration testing, konfigurasi review, network mapping, threat modeling

# Langkah 4: Analisis Risiko Jaringan
- Kualitatif: rendah/sedang/tinggi
- Semi-kuantitatif: skor 1-5
- Kuantitatif: ALE = SLE x ARO
- Contoh: DDoS pada layanan publik, kemungkinan 4, dampak 4, tingkat tinggi
- Contoh: default credential pada router, kemungkinan 3, dampak 5, tingkat tinggi
- Contoh: sniffing pada VLAN sensitif, kemungkinan 3, dampak 4, tingkat tinggi
- Contoh: kabel backbone terputus, kemungkinan 2, dampak 4, tingkat sedang
- Analisis harus konsisten, terdokumentasi, dan dapat diulang

# Langkah 5: Perlakuan Risiko Jaringan
- Avoid: hentikan aktivitas berisiko
- Contoh avoid: nonaktifkan Telnet/HTTP, matikan port tidak perlu
- Mitigate: kurangi kemungkinan/dampak
- Contoh mitigate: segmentasi VLAN, firewall ACL, IDS/IPS, MFA VPN, patching
- Transfer: alihkan sebagian risiko
- Contoh transfer: asuransi siber, SLA cloud, kontrak pihak ketiga
- Accept: terima dengan pemantauan
- Contoh accept: risiko rendah pada lab terisolasi
- Setiap kontrol harus diuji efektivitasnya

# Kontrol Keamanan Jaringan Berbasis Risiko
- Preventif: firewall dan ACL
- Preventif: segmentasi VLAN / network segmentation
- Preventif: NAC
- Preventif: VPN + MFA
- Preventif: hardening perangkat
- Preventif: patch management
- Detektif: IDS/IPS
- Detektif: SIEM dan log monitoring
- Detektif: network traffic analysis
- Detektif: file integrity monitoring
- Responsif: incident response plan
- Responsif: isolation playbook
- Responsif: backup dan restore

# Risk Register Keamanan Jaringan
- ID risiko
- Deskripsi risiko: penyebab-peristiwa-dampak
- Aset jaringan terkait
- Ancaman dan kerentanan
- Kemungkinan dan dampak
- Tingkat risiko
- Risk owner
- Opsi perlakuan dan kontrol
- Status dan tanggal review
- Contoh: R-01 DDoS menurunkan availability layanan publik, aset web server, L=4 D=4 Tinggi, owner NetAdmin, perlakuan rate limiting, CDN, IPS

# Matriks Risiko 5x5
- Sumbu X: dampak 1-5
- Sumbu Y: kemungkinan 1-5
- Skor 5x5: Ekstrem
- Skor 4x4, 4x5, 5x4: Ekstrem/Tinggi
- Skor 3x4, 3x5, 4x3: Tinggi
- Skor 2x4, 2x5, 3x3: Sedang/Tinggi
- Skor 1x1, 1x2, 1x3: Rendah
- Ekstrem: tindakan segera, eskalasi manajemen
- Tinggi: prioritas mitigasi
- Sedang: pantau dan kelola
- Rendah: pantau rutin

# Risk Appetite dan Risk Tolerance di Jaringan
- Risk appetite: selera risiko strategis
- Contoh: tidak bersedia menanggung kebocoran data pelanggan melalui jaringan
- Risk tolerance: ambang operasional terukur
- Contoh: kerentanan kritis pada perangkat jaringan harus ditambal maksimal 14 hari
- Contoh tolerance: maksimal 1 jam downtime untuk layanan kritis
- Contoh tolerance: semua akses admin jaringan wajib MFA
- Contoh tolerance: log firewall disimpan minimal 90 hari
- Tanpa appetite dan tolerance, keputusan kontrol jaringan tidak punya dasar

# Studi Kasus: Ransomware dan Lateral Movement
- Konteks: perusahaan dengan jaringan flat
- Ransomware masuk melalui endpoint
- Malware bergerak lateral ke server file
- Dampak: data terenkripsi, operasional terganggu
- Kerentanan: tanpa segmentasi, SMB terbuka, patch terlambat
- Ancaman: ransomware, credential theft
- Dampak: tinggi
- Kemungkinan: tinggi
- Perlakuan: segmentasi VLAN
- Perlakuan: blokir SMB antar-endpoint
- Perlakuan: patch management
- Perlakuan: EDR + IDS/IPS
- Perlakuan: backup terisolasi
- Pelajaran: kontrol jaringan dipilih berdasarkan skenario risiko, bukan sekadar daftar produk

# Ringkasan
- Keamanan jaringan berbasis risiko bukan sekadar kepatuhan
- ISO 31000 adalah fondasi
- ISO 27001 adalah persyaratan ISMS
- Aset jaringan harus diidentifikasi dan divaluasi
- Ancaman dan kerentanan jaringan dianalisis secara konsisten
- Kontrol jaringan dipilih berdasarkan risiko
- Dokumentasi risk register adalah bukti akuntabilitas
- Budaya risiko dimulai dari kepemimpinan

# Diskusi Kelas
- Kampus memiliki firewall dan IDS/IPS, tetapi jaringan mahasiswa dan server akademik berada di VLAN yang sama. Apakah kampus ini patuh atau aman? Jelaskan dengan kerangka risiko.
- Mengapa ISO 31000 tidak dapat digunakan untuk sertifikasi, sedangkan ISO 27001 dapat? Apa implikasinya bagi pengelolaan keamanan jaringan?
- Kapan risiko jaringan sebaiknya ditransfer dan kapan sebaiknya dimigasi?

# Latihan Kelompok
- Skenario: klinik kesehatan digital
- Jaringan Wi-Fi pasien
- Jaringan staff
- Server rekam medis elektronik
- VPN untuk dokter remote
- Koneksi ke payment gateway
- Tugas: identifikasi minimal 5 aset jaringan dan valuasi dampaknya
- Tugas: identifikasi 3 ancaman dan 3 kerentanan jaringan
- Tugas: susun risk register sederhana
- Tugas: petakan ke matriks 5x5
- Tugas: tentukan prioritas kontrol jaringan
- Output: presentasi 5 menit per kelompok

# Referensi
- ISO 31000:2018
- ISO/IEC 27001:2022, Klausul 6.1.2
- ISO/IEC 27005:2022
- ISO/IEC 27002:2022
- NIST Cybersecurity Framework
- NIST IR 8286
- TechTarget, How to implement a risk-based security strategy: 5 steps (2025)
- Deva & Jayadi (2022), Jurnal Teknologi dan Informasi

# Penutup
- Terima kasih
- Sesi tanya jawab
- Tugas: membaca ISO 27001 Klausul 6.1.2 dan mengaitkannya dengan kontrol jaringan
- Persiapan latihan kelompok
"""

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

raw = slides_md.strip()
if raw.startswith("# "):
    raw = raw[2:]

blocks = [b.strip() for b in raw.split("\n# ") if b.strip()]

for i, block in enumerate(blocks):
    lines = block.splitlines()
    title = lines[0].strip()
    bullets = [l.strip()[2:].strip() for l in lines[1:] if l.strip().startswith("- ")]

    if i == 0:
        slide = prs.slides.add_slide(prs.slide_layouts[0])
        slide.shapes.title.text = title
        if len(slide.placeholders) > 1:
            slide.placeholders[1].text = "\n".join(bullets)
    else:
        slide = prs.slides.add_slide(prs.slide_layouts[1])
        slide.shapes.title.text = title
        tf = slide.placeholders[1].text_frame
        tf.clear()
        for j, b in enumerate(bullets):
            p = tf.paragraphs[0] if j == 0 else tf.add_paragraph()
            p.text = b
            p.font.size = Pt(18)
            p.level = 0

prs.save("Sistem_Manajemen_Keamanan_Jaringan_Berbasis_Risiko.pptx")
print("File berhasil dibuat: Sistem_Manajemen_Keamanan_Jaringan_Berbasis_Risiko.pptx")