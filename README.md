<!-- Bloque M1 -->
# gpt-phase-core

Emulador de correlaciones cuánticas en marco **GPT** (`cos^2`)
con aritmética determinista **Q2.30** y control digital
verificable.

## Qué es y qué no es
- Modela correlaciones angulares `P(dtheta) = cos^2(dtheta)` frente
  al límite clásico de Wigner (`33.33 %` en `0, 30, 60` grados).
- Evalúa fase y ángulo en punto fijo `Q2.30` (`int32`, `2^-30`).
- No simula cúbits criogénicos físicos ni latencia `0.00 ns`.

## Reglas de auditoría
- Semilla fija y marginales vigiladas cerca de `0.5`.
- `R_H` es solo diagnóstico; no multiplica ecuaciones.
- Control digital medido en ciclos de reloj, no en promesas.
<!-- Bloque M2 -->
## Arranque mínimo (sin carpetas de más)
1. Crear el repo fuera de OneDrive (ej. `C:\dev\gpt-phase-core`).
2. Empezar con un archivo de cálculo y un archivo de pruebas.
3. Añadir control digital solo cuando Python pase en verde.

## Criterios de cierre v1
- Error `<= 2 ULP` frente a `float64` cuantizado a `Q2.30`.
- Convergencia estadística hacia `58.33 %` en pares distintos.
- Marginales equilibradas sin señal oculta entre salidas.
- Igualdad bit a bit al incorporar el bloque digital.
