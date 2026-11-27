# Narration Script and Exact Final Timings

- **Topic:** The Gradient Vector for $f(x, y) = x^2 + 2y^2$
- **Final Video Runtime:** **6:11.90** (`371.90 s` MP4 duration; sum of 6 scenes `6:11.87` / `371.87 s`, well under the 6:55 / 415 s ceiling)
- **Speaking Style:** Calm, patient, conversational classroom clarity with crisp inter-cue breathing cadence.
- **Audio Production Method:** Cloned presenter narration via local F5-TTS (`SWivid/F5-TTS`, `F5TTS_v1_Base`) conditioned on `assets/audio/ref_8s.wav` (`speed=1.00`, RMS tail-trimmed with 30 ms fade-out; `350.81 s` total cue speech across 39 cues), mixed at 48 kHz stereo AAC with zero clipping (`mean_volume: -20.5 dB`, `max_volume: -2.1 dB`), disclosed in `docs/AI_DISCLOSURE_AND_CREDITS.md` and the closing credits frame.

## Symbol Pronunciation Guide

| Symbol / Expression | Spoken Form in Narration |
|---|---|
| $f(x, y) = x^2 + 2y^2$ | "f of x comma y equals x squared plus two y squared" |
| $\mathbb{R}^2$ | "R two" (defined in context as all real input pairs) |
| $\frac{\partial f}{\partial x}, f_x$ | "the partial derivative with respect to x" |
| $\frac{\partial f}{\partial y}, f_y$ | "the partial derivative with respect to y" |
| $\nabla f$ | "the gradient" / "the gradient of f" |
| $\mathbf{u} = (\cos\theta, \sin\theta)$ | "u equals cosine theta comma sine theta" |
| $D_{\mathbf{u}} f$ | "D sub u of f" / "the directional derivative" |
| $\phi$ | "phi" (angle between gradient and $\mathbf{u}$) |
| $\theta$ | "theta" (angle measured from the positive $x$-axis) |
| $\|\nabla f(1,1)\| = \sqrt{20} = 2\sqrt{5} \approx 4.472$ | "root twenty, or two root five, about four point four seven two" |

---

## Scene-by-Scene Script & Final Cue Timestamps

### Scene 1 — Hook / Context (`0:00.00` – `0:31.33`, duration `31.33 s`)
- **S1_01** (`0:00.70`–`0:07.56`, `6.86 s`): "Imagine standing on a curved three-dimensional landscape above a flat coordinate grid of x and y."
- **S1_02** (`0:07.93`–`0:13.50`, `5.57 s`): "You can step in many directions, aiming to gain height as quickly as possible."
- **S1_03** (`0:13.83`–`0:21.79`, `7.96 s`): "Direction A climbs east. Direction B climbs north steeper. Direction C, angled between them, climbs faster still."
- **S1_04** (`0:22.30`–`0:30.26`, `7.96 s`): "Which direction climbs fastest without testing every path? Multivariable calculus gives the answer: the gradient."

### Scene 2 — Concept Introduction: From Two Inputs to a Surface (`0:31.33` – `1:19.33`, duration `48.00 s`)
- **S2_01** (`0:31.53`–`0:38.06`, `6.53 s`): "We begin with a multivariable function: a rule taking multiple inputs to produce one output."
- **S2_02** (`0:38.33`–`0:45.67`, `7.34 s`): "Two inputs, x and y, form an ordered pair in parentheses, locating a point on the flat coordinate plane."
- **S2_03** (`0:46.00`–`0:53.48`, `7.48 s`): "It outputs a single number, a scalar, plotted vertically on the z axis as height, z equals f of x comma y."
- **S2_04** (`0:53.80`–`1:02.16`, `8.36 s`): "Our example is f of x comma y equals x squared plus two y squared, a bowl-shaped surface called an elliptic paraboloid."
- **S2_05** (`1:02.57`–`1:09.09`, `6.53 s`): "Its domain of valid inputs is all real pairs, R two. Its range of outputs is zero and above."
- **S2_06** (`1:09.47`–`1:18.03`, `8.57 s`): "At input one comma one, f equals one plus two, which is three. So the surface point above it is one comma one comma three."

### Scene 3 — Visual Intuition: Partial Derivatives & the Gradient (`1:19.33` – `2:30.13`, duration `70.80 s`)
- **S3_01** (`1:19.47`–`1:27.29`, `7.82 s`): "To find the instantaneous rate of change right at one point, not over a long walk, we vary one input at a time."
- **S3_02** (`1:27.60`–`1:37.33`, `9.73 s`): "First, hold y constant at one, keeping y fixed while x varies. This slice cuts a cross-section, f of x comma one equals x squared plus two."
- **S3_03** (`1:37.63`–`1:48.11`, `10.47 s`): "Its tangent line gives the local slope at one comma one comma three. Its derivative, two x, is the partial derivative with respect to x, equaling two."
- **S3_04** (`1:48.53`–`1:59.27`, `10.74 s`): "Next, hold x constant at one while y varies. That slice gives one plus two y squared, whose partial derivative with respect to y is four y, equaling four."
- **S3_05** (`1:59.70`–`2:07.85`, `8.15 s`): "We pack both rates into a vector: an object with size and direction, built from coordinate entries called components."
- **S3_06** (`2:08.17`–`2:17.35`, `9.18 s`): "Placing both partial derivatives into an ordered pair defines the gradient: two x comma four y, or two comma four at one comma one."
- **S3_07** (`2:17.73`–`2:29.09`, `11.36 s`): "Crucially, the gradient lives flat in the two-dimensional x, y input plane, not pointing vertically as a surface normal. Stepping that way lifts us steeply uphill."

### Scene 4 — Worked Example: Directional Derivative & Proof of Steepest Increase (`2:30.13` – `4:17.93`, duration `107.80 s`)
- **S4_01** (`2:30.27`–`2:38.02`, `7.75 s`): "Why does two comma four give steepest ascent? Stand at one comma one in the flat plane and test any direction."
- **S4_02** (`2:38.30`–`2:47.69`, `9.39 s`): "A vector's length is its magnitude, shown with vertical bars. To compare pure directions fairly, we use a unit vector u of length one."
- **S4_03** (`2:47.97`–`2:57.01`, `9.05 s`): "At angle theta from the positive x-axis, cosine theta and sine theta give its components: u equals cosine theta comma sine theta."
- **S4_04** (`2:57.33`–`3:05.13`, `7.80 s`): "A tiny step along u gives an instantaneous height rate called the directional derivative, written D sub u of f."
- **S4_05** (`3:05.40`–`3:17.78`, `12.38 s`): "Zoom in closely and a smooth surface flattens into a tangent plane, so the rate combines x and y slopes via the dot product: multiply matching components and add into one scalar."
- **S4_06** (`3:18.07`–`3:24.72`, `6.66 s`): "For example, east along one comma zero gives two times one plus four times zero, equaling two."
- **S4_07** (`3:25.03`–`3:33.74`, `8.70 s`): "Geometrically, the dot product also equals the vector lengths multiplied by cosine phi, where phi is the angle between them."
- **S4_08** (`3:34.07`–`3:42.09`, `8.02 s`): "Since u has length one, this simplifies to: directional derivative equals the gradient magnitude times cosine phi."
- **S4_09** (`3:42.47`–`3:48.92`, `6.45 s`): "Keep the gradient fixed and rotate u around one comma one. Cosine phi can never exceed one."
- **S4_10** (`3:49.20`–`3:57.42`, `8.22 s`): "At phi equals zero degrees, u aligns with the gradient, cosine is one, giving the maximum rate and steepest increase."
- **S4_11** (`3:57.83`–`4:07.60`, `9.76 s`): "At ninety degrees, cosine is zero, meaning zero instantaneous change. At one hundred eighty degrees, cosine is minus one, steepest decrease."
- **S4_12** (`4:08.00`–`4:16.97`, `8.97 s`): "To get a unit steepest direction, we normalize the gradient: divide by its magnitude, keeping direction while making length one."

### Scene 5 — Interpretation: Numerical Result, Contours, and Zero-Gradient Caveat (`4:17.93` – `5:41.37`, duration `83.43 s`)
- **S5_01** (`4:18.07`–`4:28.00`, `9.93 s`): "Now finish the numbers at one comma one. Gradient two comma four has magnitude root twenty, or two root five, about four point four seven two."
- **S5_02** (`4:28.30`–`4:40.27`, `11.97 s`): "Dividing by two root five gives the unit steepest direction: one over root five comma two over root five, about zero point four four seven comma zero point eight nine four."
- **S5_03** (`4:40.60`–`4:53.67`, `13.07 s`): "Comparing instantaneous rates per unit plane distance: east gives two, north gives four, opposite gives minus four point four seven two, and the gradient wins at four point four seven two."
- **S5_04** (`4:54.10`–`5:07.57`, `13.47 s`): "Horizontal slices through our three-dimensional bowl drop onto the flat plane as ovals called ellipses. Height stays constant along each contour, and c equals three passes through one comma one."
- **S5_05** (`5:07.90`–`5:16.26`, `8.36 s`): "Along this contour, height never changes, so its tangent direction two comma minus one has directional derivative zero."
- **S5_06** (`5:16.57`–`5:27.65`, `11.08 s`): "Check the dot product: two comma four dot two comma minus one equals four minus four, or zero. Zero dot product means perpendicular, meeting at ninety degrees."
- **S5_07** (`5:28.07`–`5:40.31`, `12.25 s`): "One caveat at the origin: gradient zero comma zero is a critical point with no direction. Here it is a global minimum, though zero gradient can also mark a maximum or a saddle."

### Scene 6 — Summary & Credits (`5:41.37` – `6:11.87`, duration `30.50 s`)
- **S6_01** (`5:41.57`–`5:49.65`, `8.09 s`): "Across the whole surface, two x comma four y defines a vector field, assigning an input-plane arrow to every point."
- **S6_02** (`5:49.97`–`6:02.62`, `12.65 s`): "In summary: the gradient packs partial derivatives into a vector; when nonzero, it points toward steepest increase, perpendicular to contours; and its magnitude is that maximum rate."
- **S6_03** (`6:03.03`–`6:09.22`, `6.19 s`): "Together, these ideas turn any smooth surface into a clear compass for steepest ascent."
