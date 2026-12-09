# Spenser Fenton — a writeup for the Torus firmware team

Dave — you asked for signal, not a résumé. Here are two systems I've
built, what they are, and where each one maps to your stack. Every claim
here is checkable; I'd rather hand you a repo than a bullet point.

## 1. RoXaS: a private CAN bus in a 2004 Mazda RX-8

RoXaS is my dream car — a 2004 RX-8 I'm integrating a private CAN bus
system into for controls over custom lighting, body controls, and
high-level functions. This is not a kit install and it is not a class
project; it's a full vehicle wiring harness rework around a bus I
designed.

**The system.** ESP32-class nodes on the bus, a host side running the
high-level logic, custom message framing between them, and the physical
layer — termination, harness routing, and transceiver placement — done
by hand across a 2004-era car that predates most of what I wanted to
control. The bus carries lighting and body-control traffic plus the
high-level function layer; the design goal is that a node dropping off
the bus never takes the car's existing systems with it.

**Why this is the Torus stack in miniature.** Your listing calls out
serial interfaces (CAN included), hardware abstraction layers, real-time
constraints, and reading schematics/PCB layouts. The RX-8 gave me all
four at once: no datasheet-perfect lab conditions, real automotive
electrical noise, a car that will not tolerate a bus-storm hanging its
systems, and a wiring diagram I had to interpret rather than author.
[FILL: one paragraph — a specific bus problem you hit and how you
diagnosed it. Termination, ground loops, a node flooding the bus,
framing collision — the real one. This paragraph is the writeup's
backbone; Henry's rule is verified specifics over polish.]

**What I'd do differently.** [FILL: one honest "next time" — e.g.
protocol decisions, node architecture, tooling you'd standardize on.]

## 2. RTL-SDR dispatch pipeline: Python on Linux, end to end

A dispatch pipeline built around RTL-SDR ingest: radio audio in,
Whisper transcription in the middle, structured output out. The package
is hosted on a single machine — one of my rack servers — running the
full chain unattended.

The reason I'm pointing this out in a firmware application: Torus's
listing explicitly chooses Python on embedded Linux (Yocto) over C/C++
for the firmware layer, and says so up front. That's a philosophy, not a
stack detail — and it's my philosophy too. My Python-on-Linux muscle is
built exactly here: ingest pipelines, subprocess plumbing, structured
data out, all of it running unattended on a box I maintain. When your
architect says "the firmware is Python and the C is somebody else's
problem," I'm the candidate that nodding along to.

## 3. The day job, honestly

I'm a Quality/Safety/R&D specialist at Barrett Plastics (06/2022–
present). In plain terms of what I'd defend in an interview:

- **Three external ISO 9001 audits, zero nonconformances.** Not "passed
  audits" — audits where an external registrar went looking and found
  nothing. That is process discipline under adversarial review.
- **Designs, prototypes, and CAD turned into injection molds.** I don't
  just spec parts; I shepherd them through to production tooling.
- **Zero OSHA safety incidents.** In a plastics plant, that number is
  not luck; it's systems.
- **Multiple specialized-application builds around the plant.** When
  the plant needed something that didn't exist to buy, I built it —
  PLC and machine-vision work among them.

The relevance to Torus is direct: PLC/machine-vision work is the
industrial-comms world your RS-485/Modbus requirements live in, and the
audit record is the reason I can be trusted around a fleet of 1M+
data-points-per-day devices with an on-call rotation. Quality isn't a
compliance word on my résumé; it's the thing I do.

## Logistics, one line

Remote from Harrison, AR; I work Mountain Time hours without drama,
onsite in SLC occasionally is fine, and I can start on short notice.

If any of this is useful to the firmware team, I'll write up the RoXaS
repo properly — schematics, node code, the whole harness — and send it
your way. If not, no hard feelings either way; I'm glad the car has a
story worth telling.

— Spenser Fenton