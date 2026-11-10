# 01 · The Immortal Game (Classic Games)

- **Seri:** Lady Gambit
- **Dibuat:** 2026-11-04
- **Status:** pilot (revisi 2: naskah jadi ulasan partai bergaya lampau, tanpa celetukan dan pengulangan; rubrik tidak tampil; tempo langkah ≥1,3 dtk)
- **Partai:** Adolf Anderssen vs Lionel Kieseritzky, London, 21 Juni 1851, 1-0 (skakmat langkah 23)
- **Tema papan:** Rose
- **Suara:** Riva (VoxCPM2 clone)

## Tujuan episode

Penonton terpukau bahwa putih menang skakmat setelah memberikan dua benteng, satu gajah, dan menterinya, lalu penasaran menonton episode berikutnya.

## Naskah

Sumber kebenaran: `tools/lines.json` (teks, langkah per kalimat, kata pemicu langkah, panah).

| # | Langkah | Voiceover |
|---|---|---|
| 1 | — | In this game, Anderssen gave away both rooks, a bishop, and his queen, and still won. |
| 2 | e4 e5 f4 | London, 1851. White opened with the King's Gambit, offering a pawn on f4 right away. |
| 3 | exf4 Bc4 Qh4+ Kf1 | Kieseritzky accepted, then gave check from h4, forcing the white king to step aside to f1. |
| 4 | b5 Bxb5 | Next came b5, offering a pawn back, and White's bishop captured it. |
| 5 | Nf6 Nf3 … Rg1 cxb5 | From there, White left that piece hanging and pushed pawns toward his opponent's king. Black eventually won it on b5. |
| 6 | h4 Qg6 h5 Qg5 Qf3 Ng8 Bxf4 Qf6 | Black's queen was chased across the board, and a knight even had to retreat to its starting square. |
| 7 | Nc3 Bc5 Nd5 Qxb2 | Meanwhile, every white piece was aiming at the enemy king. Black answered by grabbing the pawn on b2. |
| 8 | Bd6 | That threatened both rooks. Instead of saving them, Anderssen played bishop to d6. |
| 9 | Bxg1 e5 Qxa1+ Ke2 | Black took them both, the second with check. |
| 10 | Na6 Nxg7+ Kd8 | But the attack was ready. The knight landed on g7, and the king fled to d8. |
| 11 | Qf6+ Nxf6 | Then came the final sacrifice: queen to f6, check, forcing Black to capture her. |
| 12 | Be7# | Bishop to e7 was checkmate. Three minor pieces had beaten a full army. That is why it's called the Immortal Game. |
| 13 | — | See you next game, darlings. |

## Cara membuat ulang

```
../../../../voicestudio/.venv/Scripts/python.exe ../../tools/riva_vo.py tools/lines.json assets/voice/lines [nomor]
uv run --with chess python tools/build.py
npx hyperframes check
npx hyperframes render
```

## Kredit untuk deskripsi video

Chess pieces: "Kosal" by Philatype, CC BY 4.0 (https://github.com/philatype/kosal).
