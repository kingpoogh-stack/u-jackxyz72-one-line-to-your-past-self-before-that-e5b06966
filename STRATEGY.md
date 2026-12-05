# STRATEGY — One Line to Your Past Self Before That Trade

## Baris yang dipilih (172 karakter)

> Don't long BTC at $59,700 with 25x at 2 a.m. — it dumps to $50,855 by morning, liquidates you in minutes, and your 'quick scalp' doesn't even count toward the volume event.

Trade-nya nyata dan spesifik: long BTC dengan leverage 25x di kisaran $59.700 pada malam 3 Desember 2026, beberapa jam sebelum BTC anjlok ke $50.855 (turun ~15% dalam 24 jam). Twist terakhirnya juga nyata: posisi yang ditahan kurang dari 1 menit tidak dihitung sebagai volume event BloFin — jadi bukan cuma rugi, tapi ruginya pun sia-sia.

## Pemetaan ke 5 kriteria juri

1. **Pesan ke past self sebelum trade spesifik** — Beralamat langsung ("Don't long...") ke diri sendiri di momen tepat sebelum trade: jam 2 pagi, BTC $59.700, leverage 25x. Bukan nasihat umum, melainkan satu trade yang bisa ditunjuk tanggal dan harganya.
2. **Paling tajam / paling bisa menghentikan trade** — Baris ini memberi fakta yang membatalkan alasan trade itu sendiri: harga entry, harga dump, dan hasil (likuidasi dalam hitungan menit). Past self yang membaca ini tidak punya alasan tersisa untuk menekan tombol long.
3. **Paling lucu / paling menyakitkan-benarnya** — Punchline-nya berlapis: bukan cuma kena likuidasi, tapi "quick scalp"-nya bahkan tidak dihitung ke volume event — kerugian ganda yang terasa familiar bagi siapa pun yang pernah trading demi event.
4. **Spesifik soal situasi/angka/momen nyata** — Empat angka konkret: $59.700 (entry), 25x (leverage), $50.855 (harga setelah dump), 2 a.m. (waktu trade). Ditambah detail aturan volume event yang spesifik, bukan klise "jangan serakah".
5. **Satu baris tanpa penjelasan** — Satu kalimat utuh, satu baris, tanpa paragraf atau penjelasan tambahan. File output hanya berisi baris ini + newline.

## Alternatif yang dipertimbangkan

- **A:** "Put the phone down — BTC at $59,700 is about to dump 15% to $50,855, and your 25x long will be liquidated before your coffee gets cold." (135 karakter)
  **Kenapa kalah:** Tajam dan lucu, tapi "before your coffee gets cold" adalah kiasan generik — tidak memberi fakta baru yang sekuat punchline volume-event di baris terpilih, dan tidak menyebut jam trade-nya.
- **B:** "You, 2 a.m., about to long BTC at $59,700 with 25x leverage — don't. It dumps 15% to $50,855 by morning and wipes you before your coffee's cold." (144 karakter)
  **Kenapa kalah:** Alamat ke past self-nya kuat ("You, 2 a.m."), tapi ending-nya sama generiknya dengan A dan tidak punya twist kedua; baris terpilih menang di kriteria 3 dan 4 karena punya dua lapis rasa sakit (likuidasi + volume tidak dihitung).

## Execution notes

- Guard validasi ditambahkan pada revisi (sesi ke-2): `validate_line()` menolak menulis output bila baris bukan tepat satu baris, panjangnya di luar 1–280 karakter, atau hanya whitespace — teks baris yang dinilai tidak berubah.

