# Plan cerrado — Tiquetes en la guía de salida y N.º de la empresa de transporte (sprint 12)

> **Fecha:** 2026-12-28
> **Estado:** Aprobado por el usuario el 2026-12-28. **Tiquetes en la guía (§1):** QA del usuario aprobada y en `develop` desde el 2026-12-28 (BE `ca4bcbd9`); en staging desde el 2026-12-28 (`v1.0.0-rc.20`). **N.º de la empresa de transporte (§2):** descartado por el usuario ese mismo día y retirado (§4).
> **Origen:** dos ajustes pedidos por el usuario el 2026-12-28.
> **Base:** `develop`, la `v1.0.0-rc.19` (BE `8a0fa27c`, FE `8407e579`).
> **Rama:** `ac/tiquetes-guia-numero-transportadora`, solo en el backend.
> **Commits:** BE `6528d05a` (los dos ajustes) y `26bb4026` (retira el N.º). El FE `7c5f4f0d` no se fusiona.
> **Migraciones:** ninguna. `AddCarrierNumber` se retiró sin salir de local.

## 1. Tiquetes en la guía de salida

**Causa.** La guía imprimía solo los tiquetes del pesaje de salida. En las salidas por tiquete de entrada y globales ese pesaje no existe: la mercancía sale en el mismo camión que se pesó al entrar. El sistema anterior ata a la salida ese pesaje de ingreso.

| Tipo de salida | Tiquetes que imprime |
| --- | --- |
| Por tiquete de entrada, Global | Los de entrada, elegidos en la salida **(cambia)** |
| Por depósito, Consolidada | Los del pesaje de salida, como antes |

- Las guías ya emitidas salen corregidas al reimprimirlas: el PDF se arma cada vez.
- **Lo que no cambia:** por depósito o consolidada, si la guía se imprime antes de pesar la salida, el campo sale vacío.

## 2. N.º de la empresa de transporte (descartado, §4)

Sigue el modelo del N.º de producto (`DEC-119`).

- El selector muestra «121 · Transportes Ejemplo»; sin número, solo el nombre.
- Al escribir un número sale primero, y marcada, la empresa que lo tiene: basta con Enter. Nombre y NIT siguen encontrando.
- Aplica en Báscula (registro y corrección de la salida), Bodega (recepción sin báscula), Comercio Exterior, Salidas y Vehículos.
- Las empresas nuevas toman el siguiente número. Un tercero que ya existe lo toma al recibir el rol.
- El 0 es válido: en el sistema anterior es «DESCONOCIDA».
- Mientras falte la carga de los números anteriores, las nuevas quedan sin número, para no ocupar uno del sistema anterior.

## 3. Verificación (2026-12-28, en local)

- **Pruebas, después de retirar el N.º:** 4.979 unitarias y las 242 de integración de Comercio Exterior y terceros, en verde. Modelo sin cambios pendientes.
- **Guías reales de la base local:** una por tiquete, una global (dos tiquetes) y una por depósito imprimen sus tiquetes.
- **En `develop`, tras la fusión:** suite completa del backend en verde (4.979 unitarias y 1.767 de integración).

## 4. Por qué se descartó el N.º de la empresa

El usuario decidió que no tiene sentido: los operarios se acostumbran a buscar por las iniciales o el NIT.

Queda anotado lo que se encontró, por si vuelve el tema:

- La ventana del sistema anterior no muestra el id. Su «No.» cuenta las filas cada vez que se abre, y cambia al crear o eliminar empresas.
- Busca por «No.», nombre con sigla, identificación y ciudad.

## 5. Despliegue

Con la aprobación del usuario. Solo backend, sin migraciones.
