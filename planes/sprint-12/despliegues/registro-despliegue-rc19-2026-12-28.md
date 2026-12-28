# Registro del despliegue de la `v1.0.0-rc.19`: levantes de depósitos con varios productos

> **Fecha:** 28 de diciembre de 2026. **Estado:** **`v1.0.0-rc.19` en staging** desde las 09:26 (hora de Colombia).
> **Aprobación:** del usuario, el mismo día: «Fusiona y despliega».

## 1. Qué trae

- **Frontend, depósitos con varios productos:** la franja de Levantes muestra el peso de ingreso del depósito y su saldo cuando los productos no tienen peso propio. Antes decía «sin peso de ingreso».
- **Frontend, todos los depósitos:** Esc devuelve la fila a los valores propuestos aunque el cursor esté en el peso o en la cantidad.
- **Lo que no cambia:** con varios productos la cantidad se propone con lo pendiente y no sale del peso, y los saldos cambian solo al guardar. Con un solo producto, la cantidad se sigue calculando al escribir el peso (rc.18).
- **Backend:** sin cambios de código; solo el `CHANGELOG.md` y la etiqueta.
- **Migraciones:** ninguna (siguen 63).
- **Commits:** rama `ac/saldos-levantes-varios-productos` (FE `598bfb1a`), fusionada en `develop` con `09c46533`.
- **Etiqueta:** `v1.0.0-rc.19`, anotada, en BE `8a0fa27c` y FE `8407e579`.
- **Pruebas previas:** suite del frontend 2604 de 2604, `typecheck` sin errores y lint sin errores en los archivos tocados. La del backend no se corrió: su código es el de la rc.17. Ningún paquete del backend vulnerable, y la 10.0.16 es la última 10.0.x publicada.

## 2. Por qué los saldos no se mueven al escribir

El usuario pidió que los depósitos con varios productos se comporten como el legacy. Se comprobó con tres fuentes:

- **Video de una operaria en el legacy** (2026-12-28; tres productos, un levante por producto): al escribir el peso no cambian ni las cantidades ni el saldo; el saldo cambia al guardar. Terminó con la cantidad en 0 y el peso en −5,62 kg, y el legacy lo aceptó.
- **Respuestas de la operaria:** cada referencia tiene su levante, y al llegar casi siempre se conoce solo el peso total.
- **Volcado del legacy** (468 depósitos con varios productos, 2022 a junio de 2024): el 98 % de las líneas levanta todo lo pendiente del producto, y ninguna de las 21 parciales coincide con un cálculo por peso.

En la v2 no hace falta poner 0 en los demás productos: se guarda solo la fila del que se levanta.

## 3. Pasos

1. **Respaldo manual** `e54af765-c472-4718-8619-45f3f30a0fdf`, correcto (`wms_20261228_092515_e54af765.dump`).
2. `backend` y `frontend` a la vez → `up` → `smoke` (OK; `GET /version` = `1.0.0-rc.19`, commit `8a0fa27c9bd0`).

## 4. Verificación en staging

- El pie dice `v1.0.0-rc.19`, con la sesión de Admin y sin guardar nada.
- Pendientes, facturas y depósitos dan los mismos conteos que antes (1, 4 y 1).
- El archivo publicado de la pantalla de Levantes es idéntico al del build.
- **No se vio la franja con varios productos en staging:** sus dos depósitos de importación tienen un solo producto. Se probó en local con el 2026BA00052 (cuatro productos): al escribir no cambia nada, al guardar bajan los saldos, y un peso mayor que el saldo se guarda y queda en −5,62 kg. Los levantes de prueba se retiraron.
