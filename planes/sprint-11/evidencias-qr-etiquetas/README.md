# Evidencias del QR en las etiquetas v2 (BE-2)

Plan: `../plan-cerrado-f2-qr-etiquetas-ficha-deposito-2026-12-02.md`, fase BE-2.

Generadas el 2026-12-02 contra la base local, con `LABEL_FORMAT` en `V2` y `Frontend:BaseUrl` por defecto (`http://localhost:3000`). Las etiquetas se descargaron como Coordinación de Comercio Exterior y se pasaron a PNG con `pdftoppm` a 150 ppp. El QR se decodificó en el navegador integrado con `BarcodeDetector`, sobre la imagen de la página completa.

| Imagen | Depósito | URL que lee el QR |
| --- | --- | --- |
| `etiqueta-v2-importacion.png` | 2026BA00015 | `http://localhost:3000/deposito/2026BA00015` |
| `tarjeta-v2-importacion.png` | 2026BA00015, camión QF6JV0 | `http://localhost:3000/deposito/2026BA00015?camion=e4f589d3-e05b-42c4-8abd-9516036e0352` |
| `etiqueta-v2-exportacion.png` | 2026EXP00002 | `http://localhost:3000/deposito/2026EXP00002` |
| `tarjeta-v2-exportacion.png` | 2026EXP00002 | `http://localhost:3000/deposito/2026EXP00002?camion=3067c042-9468-46d6-a53f-422a34d375f8` |
| `etiqueta-v2-inspeccion.png` | 2026INSP00007 | `http://localhost:3000/deposito/2026INSP00007` |
| `tarjeta-v2-inspeccion.png` | 2026INSP00007 | `http://localhost:3000/deposito/2026INSP00007?camion=75ac7210-6e49-4a96-b282-d9784a86d5c9` |

Cada PDF tiene una sola página y `pdftotext` muestra la leyenda «Escanee para ver el estado actual» bajo el QR. Los datos son de prueba. La página `/deposito/{número}` llega con FE-1; la lectura con un celular real queda para la QA del usuario.
