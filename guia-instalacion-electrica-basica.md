# Guia basica de instalacion electrica residencial

Esta guia resume conceptos basicos de electricidad para casa, incluyendo propiedades electricas, medidas de cable y conexiones simples para focos e interruptores.

## 1) Propiedades basicas de la electricidad

| Concepto | Descripcion breve |
|---|---|
| Tension (V) | "Presion" electrica que impulsa la corriente. |
| Corriente (A) | Flujo de carga que circula por los cables. |
| Resistencia (ohmios) | Oposicion al paso de corriente; produce calentamiento. |
| Potencia (W) | Energia por unidad de tiempo: `P = V x I`. |

Relaciones utiles:

- `P = V x I`
- `I = P / V`
- Perdidas por calor en el cable: `P = I^2 x R`

## 1.1) Formulas electricas explicadas (con ejemplos)

### Ley de Ohm

- `V = I x R`
- `I = V / R`
- `R = V / I`

Ejemplo:

- Si una carga de prueba tiene `R = 24 ohm` y la conectas a `120 V`, entonces:
- `I = 120 / 24 = 5 A`

### Potencia en corriente monofasica residencial

- `P = V x I` (carga resistiva ideal)
- Para cargas reales con desfase: `P = V x I x FP` (FP = factor de potencia)

Ejemplo 1 (resistivo):

- Un calentador de `1500 W` a `120 V`
- `I = P / V = 1500 / 120 = 12.5 A`

Ejemplo 2 (motor con FP):

- Motor de `1000 W`, `120 V`, `FP = 0.8`
- `I = P / (V x FP) = 1000 / (120 x 0.8) = 10.41 A`

### Energia consumida en recibo

- `Energia (kWh) = Potencia (kW) x tiempo (h)`

Ejemplo:

- 10 focos LED de 12 W encendidos 5 horas/dia
- Potencia total = `10 x 12 = 120 W = 0.12 kW`
- Energia diaria = `0.12 x 5 = 0.6 kWh`
- Energia mensual (30 dias) = `0.6 x 30 = 18 kWh`

### Caida de tension (aproximacion practica)

Formula simplificada monofasica:

- `DeltaV = 2 x L x I x R_cable`
- Donde:
  - `L`: longitud de un solo sentido (m)
  - `I`: corriente (A)
  - `R_cable`: resistencia del conductor (ohm/m)

Porcentaje:

- `%DeltaV = (DeltaV / V_nominal) x 100`

Ejemplo orientativo:

- `L = 30 m`, `I = 12 A`, `R_cable = 0.0052 ohm/m` (valor de ejemplo)
- `DeltaV = 2 x 30 x 12 x 0.0052 = 3.744 V`
- En 120 V: `%DeltaV = (3.744/120) x 100 = 3.12%`

Objetivo comun de diseno:

- Mantener la caida de tension en circuitos derivados cerca de `3%` (o menos) cuando sea posible.

## 2) Conductores en una instalacion de casa

- **Fase (vivo):** conductor energizado.
- **Neutro:** retorno de corriente al tablero.
- **Tierra:** proteccion; no debe usarse como retorno de carga en operacion normal.

Regla clave: el interruptor y el breaker deben cortar/proteger la **fase**, no el neutro.

## 3) Calibres de cable (referencia tipo AWG)

> Estos valores son comunes en instalaciones tipo Norteamerica (como el esquema mostrado). Siempre validar con la norma local vigente.

- Circuito de **15 A**: cable de cobre **14 AWG** (aprox. 2.08 mm2), breaker de 15 A.
- Circuito de **20 A**: cable de cobre **12 AWG** (aprox. 3.31 mm2), breaker de 20 A.

Buenas practicas:

- Nunca instalar un breaker mayor al permitido para el calibre del cable.
- Evitar mezclar calibres sin criterio tecnico en el mismo circuito.
- Considerar distancia y caida de tension en tiradas largas.

### 3.1) Calculo rapido de corriente para elegir circuito

Pasos:

1. Sumar potencias esperadas del circuito (W).
2. Calcular corriente: `I = P_total / V`.
3. Aplicar margen de seguridad para carga continua (si corresponde normativa local).
4. Elegir breaker y calibre compatibles con esa corriente y con la norma.

Ejemplo:

- Carga estimada en tomas de recamara: `1800 W` a `120 V`.
- `I = 1800/120 = 15 A`.
- Solucion tipica: pasar a circuito de 20 A con 12 AWG si se espera crecimiento de carga.

## 4) Conexion basica de foco con interruptor

Funcionamiento correcto:

1. La fase sale del breaker y entra al interruptor.
2. Del interruptor sale el "retorno" hacia el terminal central del foco.
3. El neutro va directo al terminal roscado del foco.
4. La tierra se conecta a caja/equipo segun norma.

## 5) Conexion basica de toma corriente

- Fase al borne de fase de la toma.
- Neutro al borne de neutro.
- Tierra al borne verde (y a caja metalica si aplica).

## 6) Diagramas basicos de conexion

### 6.1 Flujo general de instalacion residencial

```mermaid
flowchart LR
  A[Red / medidor] --> B[Interruptor principal]
  B --> C[Tablero de distribucion]
  C --> D[Breaker iluminacion]
  C --> E[Breaker tomacorrientes]
  D --> F[Interruptor de pared]
  F --> G[Foco]
  C --> H[Barra de neutro]
  H --> G
  C --> I[Barra de tierra]
```

### 6.2 Foco con interruptor (switch leg)

```mermaid
flowchart TB
  BRK[Breaker: fase] --> SW[Interruptor]
  SW --> RET[Retorno (negro)]
  RET --> LC[Terminal centro del foco]
  N[Neutro (blanco)] --> LS[Terminal rosca del foco]
  GND[Tierra] --> BOX[Caja/equipo]
```

Interpretacion paso a paso:

1. La fase entra al interruptor.
2. Cuando el interruptor cierra, envia fase por el retorno al foco.
3. El foco enciende porque ya tiene neutro directo.
4. La tierra solo protege partes metalicas.

### 6.3 Foco controlado desde dos puntos (apagador de escalera)

```mermaid
flowchart LR
  F[Fase desde breaker] --> S1C[Comun S1]
  S1T1[Viajero 1] --> S2T1[Viajero 1]
  S1T2[Viajero 2] --> S2T2[Viajero 2]
  S2C[Comun S2] --> L[Retorno a foco]
  N[Neutro] --> L2[Neutro a foco]
  G[Tierra] --> Cajas[Cajas y equipos]
```

Notas:

- S1 y S2 son interruptores de 3 vias (SPDT).
- La fase entra al comun de S1.
- El comun de S2 sale al foco.
- Neutro directo al foco.

### 6.4 Toma corriente basica

```mermaid
flowchart LR
  B[Breaker] --> F[Fase a terminal bronce]
  N[Barra neutro] --> NN[Neutro a terminal plata]
  T[Barra tierra] --> TT[Tierra a terminal verde]
```

### 6.5 Tomacorrientes en derivacion (varios puntos)

```mermaid
flowchart LR
  B[Breaker circuito tomas] --> T1[Toma 1]
  T1 --> T2[Toma 2]
  T2 --> T3[Toma 3]
  N[Neutro del circuito] --> T1N[Neutro T1]
  T1N --> T2N[Neutro T2]
  T2N --> T3N[Neutro T3]
  G[Tierra] --> T1G[Tierra T1]
  T1G --> T2G[Tierra T2]
  T2G --> T3G[Tierra T3]
```

Recomendaciones:

- Hacer empalmes firmes dentro de caja y con conector adecuado.
- Evitar usar el dispositivo como unico "puente" mecanico; preferir pigtail cuando la norma o buenas practicas lo indiquen.
- Mantener continuidad de tierra en todos los puntos.

## 7) Seguridad minima indispensable

- Cortar energia antes de manipular cualquier conexion.
- Verificar ausencia de tension con instrumento adecuado.
- Usar aislamiento, conectores y canalizacion correctos.
- Respetar colores de conductores y normativa local.
- Si hay duda tecnica, consultar a un electricista certificado.

## 8) Nota importante

Esta guia es educativa y simplificada. La instalacion real debe cumplir reglamentos locales (por ejemplo, NOM/RETIE/REBT/NEC, segun pais y region).

## 9) Programacion para electricidad: lenguajes y librerias

No existe un unico "lenguaje de programacion electrica". Se usan lenguajes generales + software tecnico.

Lenguajes mas usados:

- **Python:** calculos, automatizacion de memorias de calculo, analisis de datos de consumo.
- **MATLAB/Octave:** analisis de sistemas de potencia y control.
- **Julia:** simulacion numerica eficiente.
- **C/C++:** firmware en microcontroladores (protecciones, medicion, IoT electrico).

Librerias y herramientas utiles:

- **Python + pandapower:** flujo de carga y analisis de redes electricas.
- **Python + PyPSA:** modelado de sistemas de energia.
- **Python + numpy/pandas/matplotlib:** calculos y reportes tecnicos.
- **OpenDSS (motor de simulacion) + Python (opendssdirect):** distribucion electrica.
- **SPICE (ngspice/LTspice):** simulacion de circuitos electronicos/analogicos.

Si quieres, en la siguiente version te agrego un mini script en Python que:

1. reciba potencia total y voltaje,
2. calcule corriente estimada,
3. estime caida de tension por longitud,
4. sugiera calibre preliminar (solo educativo, no normativo).
