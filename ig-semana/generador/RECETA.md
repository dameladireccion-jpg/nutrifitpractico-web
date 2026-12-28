# Programar historias NutriFit (Meta Business Suite, Claude in Chrome)
Solo la semana en curso (lun-dom). FB = MP4 + «Añadir enlace»; IG = PNG + sticker «Enlace» (IG no admite enlace en vídeo).
Composer: https://business.facebook.com/latest/story_composer?asset_id=1339942325872650&business_id=1185736950036244
1. Navegar, esperar 6 s, JS: anular HTMLInputElement.prototype.click para type=file (dar aria-label «nfup archivo», añadir al body) y pulsar «Añadir foto o vídeo»; find + file_upload.
2. FB (JS): «Añadir enlace» → input placeholder /enlace/ (setter nativo + evento input) → «Aplicar» → combobox: desmarcar nutrifitpractico → «Programar».
3. IG (clics, ventana 1536x674): selector (860,117) desmarcar FB (189,201), cerrar; Editar (629,279); Más stickers (253,352); Enlace (571,177); enlace (572,367); texto (560,459); Aplicar (696,511); Aplicar editor (1303,609).
4. Fecha: input dd/mm/aaaa; botón «Mes siguiente» por innerText; día = [role=gridcell] [role=button] dentro del calendario.
5. Hora: focus+select del spinbutton horas/minutos y escribir con teclado; verificar aria-valuenow y fecha; último botón «Programar». Éxito = URL content_calendar.
No usar eval (CSP). No tocar campos antes de que cargue la vista previa (Escape si sale la ayuda).
