# 06 · The Bishops' Hunt (Classic Games)

- **Seri:** Lady Gambit
- **Dibuat:** 2026-11-05
- **Partai:** Louis Paulsen vs Paul Morphy, 1st American Chess Congress, New York, 1857, 0-1 (Paulsen menyerah setelah langkah 28)
- **Pembukaan:** Four Knights Game: Spanish Variation (C48)
- **Tema papan:** Peach · **Set bidak:** Kosal
- **Suara:** ElevenLabs (Sarah, model eleven_v4; paket berbayar)
- **Dicek:** PGN sah (python-chess); 28...Be3 mengancam Rxh2+; 29.Bxe3 Rhxh2+ 30.Kg1 Reg2# (Stockfish 19), pertahanan terbaik 29.Rf2 kehilangan benteng (-8,5); tidak ganda di games.csv. Sumber PGN: Wikipedia (Paul Morphy, Notable games).
- **Tempo:** rata-rata ±2,8 dtk per langkah; suara utuh per kalimat, langkah yang disebut jatuh tepat di katanya; langkah pertama baru jalan setelah hook selesai.

## Tujuan episode

Penonton melihat Morphy mengorbankan menteri (17...Qxf3!!) lalu dua gajahnya menyerang raja putih tanpa henti.

## Naskah

Sumber kebenaran: `tools/script.py` → `tools/lines.json` (dibuat `tools/make_lines.py`); judul, tema dan hook di `tools/episode.json`.

| # | Langkah | Voiceover |
|---|---|---|
| 1 | — | In this game, Morphy gave his queen away for a bishop, and his two bishops chased the white king to its end. |
| 2 | ply 1–2 | New York, 1857. Paulsen opened with e4, and Morphy answered with e5. |
| 3 | ply 3–4 | White developed to f3, and Black defended from c6. |
| 4 | ply 5–6 | The second white knight came to c3, and Black mirrored it on f6. |
| 5 | ply 7–8 | Paulsen's bishop went to b5, and Morphy aimed his at f2 from c5. |
| 6 | ply 9–10 | White castled first, and Black followed. |
| 7 | ply 11–12 | Then White grabbed the e5 pawn, and a rook came to e8, hitting the knight. |
| 8 | ply 13–14 | The knight took on c6, and Black recaptured with the d-pawn, opening lines. |
| 9 | ply 15–16 | The bishop retreated to c4, and Black chased it with b5. |
| 10 | ply 17–18 | It dropped back to e2, and Morphy's knight snapped up e4. |
| 11 | ply 19–20 | White traded knights there, and the rook took back, now active in the centre. |
| 12 | ply 21–22 | Paulsen hit that rook with his bishop on f3, and it stepped back to e6. |
| 13 | ply 23–24 | White played c3, and the black queen jumped into d3, deep in White's camp. |
| 14 | ply 25–26 | Paulsen gained space with b4, and the dark bishop retreated to b6. |
| 15 | ply 27–28 | He pushed a4 as well, and Black captured it. |
| 16 | ply 29–30 | The queen recaptured there, and the light bishop came to d7. |
| 17 | ply 31–32 | White guarded the second rank with a rook on a2, and Morphy doubled on the e-file. |
| 18 | ply 33 | Paulsen's queen went to a6, far away from her own king. |
| 19 | ply 34 | Now the key move: Morphy gave up his queen on f3, taking the bishop. |
| 20 | ply 35–36 | White took the queen, and the rook checked from g6 down the open file. |
| 21 | ply 37–38 | The king hid in the corner, and a bishop came to h3, threatening a deadly check on g2. |
| 22 | ply 39–40 | Paulsen freed f1 with a rook to d1, and the bishop checked on g2. |
| 23 | ply 41–42 | The king stepped to g1, and Black took on f3, uncovering a check from the rook. |
| 24 | ply 43–44 | It ran to f1, and the bishop returned to g2 with check. |
| 25 | ply 45–46 | Back to g1 it went, and h3 brought another check. |
| 26 | ply 47–48 | The king returned to the corner, and the dark bishop captured on f2. |
| 27 | ply 49–50 | Paulsen offered his queen back on f1, and Black accepted. |
| 28 | ply 51–52 | The rook recaptured, and Black's rook invaded e2. |
| 29 | ply 53–54 | White's other rook went to a1, and Black swung across to h6, aiming at h2. |
| 30 | ply 55–56 | Paulsen tried d4, and the bishop moved to e3, closing the trap. He resigned. |
| 31 | — | Why resign? Black was about to take on h2 with check, and mate would follow. |
| 32 | *seandainya:* Bxe3 Rhxh2+ Kg1 Reg2# | If White had taken the bishop on e3, a rook would take h2 with check, the king would go to g1, and the other rook would mate on g2. |
| 33 | *papan kembali ke posisi akhir* | The best defence, a rook to f2, only gave back a whole rook, so Paulsen ended it there. |
| 34 | — | One queen given away, two bishops that never stopped checking. See you next game, darlings. |

## Kredit untuk deskripsi video

Chess pieces: "Kosal" by Philatype, CC BY 4.0 (https://github.com/philatype/kosal).
