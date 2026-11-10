# 07 · Four Offers (Classic Games)

- **Seri:** Lady Gambit
- **Dibuat:** 2026-11-05
- **Partai:** Edwin Adams vs Carlos Torre, New Orleans, 1920, 1-0 (Torre menyerah setelah langkah 23)
- **Pembukaan:** Philidor Defense (C41)
- **Tema papan:** Rose · **Set bidak:** Kosal
- **Suara:** ElevenLabs (Sarah, model eleven_v4; paket berbayar)
- **Dicek:** PGN sah (python-chess); 23...Qxb7 24.Rxe8+ Rxe8 25.Rxe8# (python-chess); langkah lain kehilangan menteri atau benteng (+9,5 Stockfish 19); tidak ganda di games.csv. Sumber PGN: Edward Winter, chesshistory.com/winter/extra/adamstorre.html. Catatan: Winter dan Wikipedia meragukan partai ini benar-benar dimainkan — disebut di baris 31.
- **Tempo:** rata-rata ±2,8 dtk per langkah; suara utuh per kalimat, langkah yang disebut jatuh tepat di katanya; langkah pertama baru jalan setelah hook selesai.

## Tujuan episode

Penonton memahami tema baris belakang: menteri putih ditawarkan berkali-kali dan tidak bisa diambil karena mat di e8.

## Naskah

Sumber kebenaran: `tools/script.py` → `tools/lines.json` (dibuat `tools/make_lines.py`); judul, tema dan hook di `tools/episode.json`.

| # | Langkah | Voiceover |
|---|---|---|
| 1 | — | In this game, Adams offered his queen again and again, and Torre could never take her. |
| 2 | ply 1–2 | New Orleans, 1920, as the game was published. Adams opened with e4, and Torre answered with e5. |
| 3 | ply 3–4 | The knight came to f3, and Black chose the Philidor with d6. |
| 4 | ply 5–6 | White struck with d4, and Black took the pawn. |
| 5 | ply 7–8 | The queen recaptured in the centre, and a knight hit her from c6. |
| 6 | ply 9–10 | Adams pinned it with his bishop on b5, and Torre covered with a bishop on d7. |
| 7 | ply 11–12 | White took the knight on c6, and Black's bishop recaptured. |
| 8 | ply 13–14 | The second white knight came to c3, and Black developed to f6. |
| 9 | ply 15–16 | White castled, and the dark bishop went to e7. |
| 10 | ply 17–18 | The knight jumped to d5, and Black traded it off. |
| 11 | ply 19–20 | The e-pawn recaptured, and Torre castled too. |
| 12 | ply 21–22 | A bishop came to g5, eyeing the knight, and Black challenged the centre with c6. |
| 13 | ply 23–25 | White supported with c4. Black exchanged on d5, and the c-pawn took back. |
| 14 | ply 26–27 | Torre put a rook on e8, and Adams answered on the same file. |
| 15 | ply 28–29 | Black pushed a5, and White lifted a rook to e2. |
| 16 | ply 30–31 | Torre claimed the c-file with a rook on c8, and Adams doubled behind his first rook. |
| 17 | ply 32–34 | The black queen went to d7. White gave up his bishop for the knight on f6, and Black recaptured. |
| 18 | ply 35 | Now the key idea: White's queen went to g4, offering herself to the black queen. |
| 19 | ply 36 | Taking her would lose to mate on the back rank, so Torre moved to b5. |
| 20 | ply 37 | Adams offered again on c4. |
| 21 | ply 38 | Torre returned to d7, keeping an eye on e8. |
| 22 | ply 39 | Then the queen went to c7, a third offer. |
| 23 | ply 40 | Black's queen slipped back to b5. |
| 24 | ply 41–42 | White pushed a4, and the black queen grabbed it. |
| 25 | ply 43 | A rook stepped up to e4, offering yet more. |
| 26 | ply 44 | Torre retreated once more to b5. |
| 27 | ply 45 | Finally the queen took on b7, and Black resigned. |
| 28 | — | Why resign? His queen and his rook on c8 were both attacked, and e8 still had to be guarded. |
| 29 | *seandainya:* Qxb7 Rxe8+ Rxe8 Rxe8# | If Black had taken the queen on b7, a rook would capture on e8 with check, Black would take back, and the other rook would mate. |
| 30 | *papan kembali ke posisi akhir* | Back in the real game, every remaining try dropped the queen or a rook, so Torre gave up. |
| 31 | — | One footnote: chess historians still doubt this game was ever played over the board. |
| 32 | — | Four offers, and not one could be accepted. See you next game, darlings. |

## Kredit untuk deskripsi video

Chess pieces: "Kosal" by Philatype, CC BY 4.0 (https://github.com/philatype/kosal).
