# 02 · The Rook on f6 (Classic Games)

- **Seri:** Lady Gambit
- **Dibuat:** 2026-11-04
- **Partai:** Robert James Fischer vs Pal Benko, US Championship, New York, 30 Desember 1963, 1-0 (Benko menyerah setelah langkah 21)
- **Pembukaan:** Pirc Defense, Austrian Attack (B09)
- **Tema papan:** Rose · **Set bidak:** Kosal
- **Suara:** Riva (VoxCPM2 clone)
- **Tempo:** rata-rata 2,8 dtk per langkah; suara Riva utuh per kalimat (tidak dipotong), langkah yang disebut jatuh tepat di katanya dan boleh langsung berurutan; langkah pertama baru jalan setelah hook selesai. Durasi 157 dtk. Naskah ditulis ulang 2026-11-05 agar suara mengisi tempo: satu kalimat untuk 1–3 langkah.
- **Dicek:** PGN sah (python-chess), posisi akhir +7 untuk putih menurut Stockfish 19, tidak ganda di games.csv

## Tujuan episode

Penonton terpukau oleh satu langkah benteng yang tenang (19.Rf6!!) yang tidak bisa dimakan, karena memakannya membuka jalan skakmat di h7.

## Naskah

Sumber kebenaran: `tools/lines.json` (teks, langkah per kalimat, kata pemicu langkah, panah).

| # | Langkah | Voiceover |
|---|---|---|
| 1 | — | In this game, Fischer left his rook where Black could take it, and won in twenty-one moves. |
| 2 | e4 g6 | New York, 1963. Fischer opened with his king's pawn, and Benko answered with g6. |
| 3 | d4 Bg7 | White took more of the centre with d4, and the bishop settled on g7. |
| 4 | Nc3 d6 f4 | The knight came out to c3, Black played d6, and Fischer pushed his f-pawn two squares: the Austrian Attack against the Pirc. |
| 5 | Nf6 Nf3 O-O | Benko developed to f6, Fischer matched him on f3, and Black castled early. |
| 6 | Bd3 Bg4 | Fischer placed a bishop on d3, and Benko replied with g4, pinning the knight to the queen behind it. |
| 7 | h3 Bxf3 Qxf3 | With h3, Fischer asked that piece to decide. It captured on f3, and White recaptured. |
| 8 | Nc6 Be3 | Benko brought his second knight to c6, and White's dark-squared bishop arrived on e3. |
| 9 | e5 dxe5 dxe5 | Then Black struck at the centre with e5. The pawns met on that square, and they were traded off. |
| 10 | f5 gxf5 Qxf5 | White pushed again with f5. Benko captured it, and the white queen took back, now standing deep in Black's half. |
| 11 | Nd4 Qf2 | A knight leapt to d4, hitting her on f5 and the pawn on c2. Fischer calmly stepped back to f2. |
| 12 | Ne8 O-O Nd6 | The piece on f6 dropped back to e8, White castled, and it came forward again to d6. |
| 13 | Qg3 Kh8 | The queen swung across to g3, and Benko tucked his king into the corner on h8. |
| 14 | Qg4 c6 Qh5 Qe8 | Next stop was g4. After Black's c6, it went on to h5, aiming straight at h7, and Benko replied on e8. |
| 15 | Bxd4 exd4 | Then Fischer swapped off on d4, and Black recaptured with a pawn. |
| 16 | Rf6 | Now the key move: rook to f6, right in front of the black bishop. |
| 17 | — | Taking it would have cost the game. One pawn push, and mate on h7 could not be stopped. |
| 18 | Kg8 e5 h6 | Benko moved his king to g8 instead. Fischer played e5 anyway, and Black answered with h6. |
| 19 | Ne2 | Finally, the knight on c3 headed toward the kingside, and Benko resigned. |
| 20 | — | Why resign? The pawn on e5 attacked the knight on d6, and Black had no good way out. |
| 21 | *seandainya:* Nf5 Qxf5 Bxf6 Qh7# | Suppose the knight had run to f5. The queen would take it, Black would capture on f6, and queen to h7 would be mate. |
| 22 | *papan kembali ke posisi akhir* | Back in the real game, the best try was c5, but taking on d6 still wins the knight, a full piece for Fischer. |
| 23 | — | One quiet rook move decided everything. See you next game, darlings. |

Baris 20–22 mengulas kenapa Benko menyerah (dicek Stockfish 19, depth 24–30): kuda d6 diserang e5. Kalau kuda menyingkir (Nf5/Nb5/Nc4/Nc8) → skakmat dalam 2; 21...Bxf6 → skakmat dalam 3; pertahanan terbaik 21...c5 22.Rxd6 → putih unggul satu bidak penuh (+7,6). Selama variasi, label "IF BLACK PLAYED ON" tampil di atas papan, lalu bidak kembali ke posisi akhir yang asli.

## Kredit untuk deskripsi video

Chess pieces: "Kosal" by Philatype, CC BY 4.0 (https://github.com/philatype/kosal).
