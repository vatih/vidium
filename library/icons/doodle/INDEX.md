# Doodle icons

Ikon gaya doodle/tulisan tangan untuk animasi. `svg/` (utama, bisa diwarnai ulang) dan `png/` (nama sama). Sumber Figma: `doodle-icons.fig`.

PNG kecil (ukuran asli, mis. 85x150), jadi untuk video pakai SVG. Kategori `logos` berisi logo merek pihak lain, hati-hati dipakai.

Pakai: salin file yang dibutuhkan ke `assets/` episode (HyperFrames hanya baca file di folder episode). Warna asli hitam; ganti `fill` di SVG untuk warna lain.

## arrows (24)

arrow-circle-down, arrow-circle-left, arrow-circle-right, arrow-circle-up, arrow-down, arrow-left, arrow-ne, arrow-nw, arrow-right, arrow-se, arrow-single-down, arrow-single-left, arrow-single-right, arrow-single-up, arrow-square-down, arrow-square-left, arrow-square-right, arrow-square-up, arrow-sw, arrow-up, chevrons-down, chevrons-left, chevrons-right, chevrons-up

## currency (8)

dollar, euro, franc, pound, ruble, rupee, won, yen

## e-commerce (27)

bag-2, bag, basket, box-2, box, card-2, card-3, card, cart-add, cart-delete, cart-remove, conveyor-belt, factory, hand-truck, location, offer, qr, sale, shop, shopping-cart-2, shopping-cart-3, shopping-cart, tag-2, tag, truck, unbox, warehouse

## emojis (14)

confused-emoji, cool-emoji, crying-emoji, grinning-squinting-emoji, happy-emoji, heart-eyes-emoji, laugh-emoji, sad-emoji, shocked-emoji, smiling-emoji, smiling-with-eyes-emoji, surprised-emoji, wink-emoji, worried-emoji

## files (24)

file-attachment, file-audio, file-code, file-contract, file-csv, file-figma, file-form, file-image-2, file-image, file-invoice, file-jpg, file-list, file-mov, file-mp4, file-notes, file-pdf, file-png, file-spreadsheet, file-svg, file-text, file-vector, file-zip, file, png

## finance (15)

bank, bill, cash, coin-2, coin, dollar, money-plant, piggy-bank, safe, saving, trend-down-square, trend-down, trend-up-square, trend-up, wallet

## food (14)

burger, cake, candy, cutlery, dish, drink, egg, fork, ice-cream, pizza-2, pizza, popsicle, spoon, water

## gender symbols (12)

bisexual, femaile, gay, genderless, hetro, intersex, lesbian, male, non-binary-transgender, other-gender, transgender-2, transgender

## hand gestures (46)

2-double-tap, 2-scroll-left, 2-scroll-right, 2-scroll-up-1, 2-scroll-up, 2-tap-1, 2-tap, 2-touch-hold, 3-scroll-down, 3-scroll-up, 3-tap-scroll, 3-tap, clap, double-tap, folded-hands, free-drag, hand, horizontal-scroll, multi-touch, ok, page-move, point-down, point-left, point-right, point-up, rotate, scan-fingerprint, scan, screen-rotate, scroll-down, scroll-left-1, scroll-left, scroll-up, swipe-left, swipe-right, tap-1, tap, thumbs-down, thumbs-up, touch-hold, v, vibrate, wave-left, wave-right, zoom-in, zoom-out

## health (19)

blood-bag, blood, bottle, dropper, first-aid, firstaid-2, flask-round, flask, heart-beat, injection, lungs, medical-logo, microscope, pills, stethoscope, tablet, test-tube, tooth, wheelchair

## interface (177)

Info, analytics, arrow-down, arrow-up, arrow, at-the-rate, backward, bell-2, bell, bluetooth, bookmark, bulb, calculator, calendar, call, camera, caution, center-align-2, center-align, checklist, clock, cloud-down, cloud-up, cloud, cookie, copy, crop, cross, cut, dashboard-2, dashboard-3, dashboard-4, dashboard, delete, diamond, doc-add, doc-remove, doc, download, drawer, eject, eraser, fast-forward, fast-rewind, filter, flag-2, flag, flip, floppy, folder-add, folder-delete, folder-empty, folder-remove, folder, forward, gift, globe, grid-2, grid, headphone, heart, hide, home-1, home, key, layer, left-align-2, left-align, link, list, location-pin, lock, login, logout, magic-wand, mail-gift, mail-open, mail-surprise, mail, map, maximize, megaphone, menu-2, menu, message-2, message, mic-2, mic, minimize, move, music-2, music-3, music, mute, navigation-2, navigation, note, paint-bucket, paper-clip-2, paper-clip, paste, pause, pen-tool, pen, pencil-2, pencil-3, pencil-ruler, pencil, phone-setting, phone, photo, pie, pin, play, puzzle-2, puzzle, question-2, question, record, rectangle, right-align-2, right-align, rss, ruler, scan, search, send-2, send-3, send, server, setting-2, setting-3, setting, shape, shield-2, shield, shuffle, signal, speaker, square, star, stopwatch, suitcase, sun-2, sun-3, sun-4, sun, switch-1, switch, sync, tablet, target-2, target, thumbs-up, tick-2, tick, transform, tree-2, tree, trophy, unhide, unlink, upload, user-add, user-caution, user-delete, user-female, user-male, user-remove, user, video-camera, volume-down, volume-up, zap, zoom-in, zoom-out-1, zoom-out

## logos (27)

apple, behance, codepen, dribbble, dropbox, facebook-2, facebook, fb-messenger, google, instagram, linkedin, paypal, pinterest, product hunt, skype, snapchat, spotify, tik tok, tumblr, twitch, twitter, uber, webflow, whatsapp, windows, y-combinator, youtube

## misc (16)

automation, bot, bug, bus, car, chip, coffee-cup-1, coffee-cup-2, fire, hot-air-balloon, plane, rocket, satellite, server, ship, trophy

## objects (15)

anchor, balloon-2, balloon, camera, crown, flashlight, frame, guitar, movie-clapper, paint-brush-2, paint-brush, paint-bucket, paint-roller, sofa, tv

## weather (13)

Vector, cloudy-day, cloudy-night, night, rain-heavy, rain-light, snow, snowflake, snowman, sunny, thunderstorm, tornado, wind


## lines (28), folder `svg/lines/`

Garis doodle tulisan tangan berbasis **stroke** (bukan fill), jadi bisa dianimasikan seolah sedang digambar. Tiap shape satu `<path>` kontinu dengan `pathLength="1"`. Kecuali cross-out, underline-double, emphasis, dan burst, yang terdiri dari beberapa path. Tidak ada versi PNG.

- garis bawah.. underline-1, underline-2 (bolak-balik), underline-double, underline-swoosh, underline-wavy, strike
- lingkaran/bingkai.. circle-1, circle-2 (dua putaran), circle-round, box, bracket-corner, brace-left, brace-right
- coretan.. cross-out, scribble-out, highlight (stabilo tebal)
- pola.. squiggle, zigzag, loops, spiral
- panah.. arrow-curve, arrow-straight, arrow-loop, arrow-down-curve
- tanda.. check, star, emphasis, burst

Warna.. `stroke="currentColor"` (inline SVG ikut `color` CSS; sebagai `<img>` jadi hitam, ganti atribut `stroke`). Tebal.. ubah `stroke-width`.

Animasi draw-on (inline SVG).. `path { stroke-dasharray:1; stroke-dashoffset:1 }` lalu tween `stroke-dashoffset` ke 0 (GSAP: `gsap.to(path,{strokeDashoffset:0,duration:0.8})`).

Generator.. `python library/tools/doodle_lines.py` (bentuk didefinisikan di sana, seed tetap).
