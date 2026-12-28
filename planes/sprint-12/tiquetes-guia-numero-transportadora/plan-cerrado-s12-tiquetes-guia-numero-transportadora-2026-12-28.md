# Plan cerrado — Tiquetes en la guía de salida y N.º de la empresa de transporte (sprint 12)

> **Fecha:** 2026-12-28
> **Estado:** Aprobado por el usuario el 2026-12-28 y ejecutado en local. Falta su QA, la fusión en `develop` y la carga de los números (§4).
> **Origen:** dos ajustes pedidos por el usuario el 2026-12-28.
> **Base:** `develop`, la `v1.0.0-rc.19` (BE `8a0fa27c`, FE `8407e579`).
> **Rama:** `ac/tiquetes-guia-numero-transportadora`, en los dos repos.
> **Commits:** BE `6528d05a`, FE `7c5f4f0d`.
> **Migraciones:** una, `AddCarrierNumber`: columna nula e índice único filtrado en `stakeholders`.

## 1. Tiquetes en la guía de salida

**Causa.** La guía imprimía solo los tiquetes del pesaje de salida. En las salidas por tiquete de entrada y globales ese pesaje no existe: la mercancía sale en el mismo camión que se pesó al entrar. El sistema anterior ata a la salida ese pesaje de ingreso.

| Tipo de salida | Tiquetes que imprime |
| --- | --- |
| Por tiquete de entrada, Global | Los de entrada, elegidos en la salida **(cambia)** |
| Por depósito, Consolidada | Los del pesaje de salida, como antes |

- Las guías ya emitidas salen corregidas al reimprimirlas: el PDF se arma cada vez.
- **Lo que no cambia:** por depósito o consolidada, si la guía se imprime antes de pesar la salida, el campo sale vacío.

## 2. N.º de la empresa de transporte

Sigue el modelo del N.º de producto (`DEC-119`).

- El selector muestra «121 · Transportes Ejemplo»; sin número, solo el nombre.
- Al escribir un número sale primero, y marcada, la empresa que lo tiene: basta con Enter. Nombre y NIT siguen encontrando.
- Aplica en Báscula (registro y corrección de la salida), Bodega (recepción sin báscula), Comercio Exterior, Salidas y Vehículos.
- Las empresas nuevas toman el siguiente número. Un tercero que ya existe lo toma al recibir el rol.
- El 0 es válido: en el sistema anterior es «DESCONOCIDA».
- Mientras falte la carga de los números anteriores, las nuevas quedan sin número, para no ocupar uno del sistema anterior.

## 3. Verificación (2026-12-28, en local)

- **Pruebas:** backend completo en verde (4.995 unitarias y 1.769 de integración). En el frontend, 432 de los módulos tocados, lint y typecheck; la suite completa del frontend queda para la integración.
- **Guías reales de la base local:** una por tiquete, una global (dos tiquetes) y una por depósito imprimen sus tiquetes.
- **Báscula, en pantalla:** con dos empresas de prueba, «2» y Enter elige la empresa N.º 2, aunque otras tengan un 2 en el nombre o el NIT; buscar por NIT sigue funcionando.
- La revisión en pantalla se hizo en una copia temporal de la base, ya borrada. Los demás selectores no se abrieron en pantalla: comparten el componente y el rótulo.

## 4. En espera: la carga de los números

**No se sabe qué número escribe el operario.** La lista de empresas del sistema anterior muestra una columna «No.» que solo cuenta las filas y no coincide con el id. En productos sí se veía el id.

- **Hace falta:** dos o tres ejemplos del operario (número que escribe y empresa que espera) o una foto de la lista.
- **Con eso se hace:** la carga en las empresas existentes, el mismo dato en el importador y la regla para los 5 pares de ids que se unieron en una sola empresa.
- **Hasta entonces** los selectores se ven como hoy y buscan por nombre y NIT.

## 5. Despliegue

Con la aprobación del usuario: respaldo, `migrate` y, cuando se conozca su origen, la carga de los números.
