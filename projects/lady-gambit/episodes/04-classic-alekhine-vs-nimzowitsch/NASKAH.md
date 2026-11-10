# 04 · Out of Moves (Classic Games)

- **Seri:** Lady Gambit
- **Dibuat:** 2026-11-05
- **Partai:** Alexander Alekhine vs Aron Nimzowitsch, San Remo, San, 21 Januari 1930, 1-0 (Nimzowitsch menyerah setelah langkah 30)
- **Pembukaan:** French Defense: Winawer, Advance Variation (C17)
- **Tema papan:** Mint · **Set bidak:** Kosal
- **Suara:** ElevenLabs (Sarah, model eleven_v4; free tier — belum ada lisensi komersial)
- **Dicek:** PGN sah (python-chess); posisi akhir +8 untuk putih (Stockfish 19, depth 26); tidak ganda di games.csv
- **Tempo:** rata-rata ±2,8 dtk per langkah; suara utuh per kalimat, langkah yang disebut jatuh tepat di katanya; langkah pertama baru jalan setelah hook selesai.

## Tujuan episode

Penonton memahami zugzwang: hitam kalah tanpa sekali pun diskak, karena tiga bidak putih berjajar di lajur c dan kuda c6 terpaku.

## Naskah

Sumber kebenaran: `tools/lines.json` (teks, langkah per kalimat, kata pemicu langkah, panah); judul, tema dan hook di `tools/episode.json`.

| # | Langkah | Voiceover |
|---|---|---|
| 1 | — | In this game, Nimzowitsch lost without a single check, because every move he had left made things worse. |
| 2 | e4 e6 | San Remo, 1930. Alekhine opened with e4, and Nimzowitsch chose the French with e6. |
| 3 | d4 d5 | White took the centre with d4, and Black challenged it at once with d5. |
| 4 | Nc3 Bb4 | The knight came to c3, and the bishop pinned it from b4. |
| 5 | e5 c5 | Alekhine pushed past with e5, and Black hit back at the base with c5. |
| 6 | Bd2 Ne7 | White unpinned with the bishop on d2, and Black developed to e7. |
| 7 | Nb5 Bxd2+ | Then a surprise: White's knight jumped to b5, and Black traded his bishop on d2 with check. |
| 8 | Qxd2 O-O | Alekhine's queen recaptured, and Black castled, hoping for counterplay later. |
| 9 | c3 b6 | White reinforced d4 with c3, and Black prepared a fianchetto with b6. |
| 10 | f4 Ba6 | The f-pawn advanced to f4, and that bishop appeared on a6, eyeing White's king. |
| 11 | Nf3 Qd7 | A knight went to f3, and the black queen stepped up to d7. |
| 12 | a4 Nbc6 | Alekhine grabbed space with a4, and the second knight came to c6. |
| 13 | b4 cxb4 cxb4 | Then b4. Black took it, and White recaptured with the c-pawn, opening the c-file. |
| 14 | Bb7 Nd6 | The bishop went back to b7, and the knight landed on d6, deep in Black's camp. |
| 15 | f5 a5 | Black played f5 to close the kingside, and the a-pawn marched on to a5. |
| 16 | Nc8 Nxb7 Qxb7 | The knight on e7 dropped back to c8, White took the bishop on b7, and the queen recaptured. |
| 17 | a6 Qf7 | Then a6 fixed Black's queenside, and Black regrouped on f7. |
| 18 | Bb5 N8e7 | The light-squared bishop arrived on b5, and the knight returned to e7. |
| 19 | O-O h6 | Only now did Alekhine castle, and Black made room for his king with h6. |
| 20 | Rfc1 Rfc8 | White put a rook on c1, and Black mirrored it on c8. |
| 21 | Rc2 Qe8 | White moved up to c2, and the black queen dropped back to e8. |
| 22 | Rac1 Rab8 | The other white rook joined on c1, and Black brought his own to b8. |
| 23 | Qe3 Rc7 | Alekhine's queen went to e3, and Black defended from c7. |
| 24 | Rc3 Qd7 | White's rook stepped forward to c3, and the queen moved to d7. |
| 25 | R1c2 Kf8 | The second rook settled behind it on c2, and Black's king walked to f8. |
| 26 | Qc1 Rbc8 | Then the queen slipped behind both rooks on c1, forming a battery, and Black doubled on c8. |
| 27 | Ba4 b5 | The bishop moved to a4, and Black tried to break free with b5. |
| 28 | Bxb5 Ke8 | Alekhine simply took that pawn, and the black king stepped to e8. |
| 29 | Ba4 Kd8 | The bishop returned to a4, and Black continued to d8. |
| 30 | h4 | Then the quiet h4, a waiting move, and Nimzowitsch resigned. |
| 31 | — | Why resign? The knight on c6 was pinned and attacked again and again, and almost every black move lost material. |
| 32 | *seandainya:* Ke8 b5 Rb8 bxc6 | Suppose the king had stepped back to e8. White's b-pawn would advance to b5, a rook would go to b8, and the pinned knight would fall. |
| 33 | *papan kembali ke posisi akhir* | Back in the real game, Black was in zugzwang: any move made his position worse, so he gave up. |
| 34 | — | One quiet squeeze, and not a single check. See you next game, darlings. |

Baris 31–33 mengulas kenapa Nimzowitsch menyerah: kuda c6 terpaku, dan hampir setiap langkah hitam kehilangan bidak. Variasi yang dimainkan: 30...Ke8 31.b5 Rb8 32.bxc6 (kuda jatuh, +8). Selama variasi, label "IF BLACK PLAYED ON" tampil di atas papan, lalu bidak kembali ke posisi akhir yang asli.

## Kredit untuk deskripsi video

Chess pieces: "Kosal" by Philatype, CC BY 4.0 (https://github.com/philatype/kosal).
