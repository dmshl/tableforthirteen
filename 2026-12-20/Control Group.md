# Header
Before Scoring 13 Threats, I Tested the Model on Two With Real Data
Asteroids and supervolcanoes are the control group. Here's where my method breaks on them.

Spec v1.0 · commit [hash] · Dec 20, 2026

# Opening

On February 15, 2013, a rock about 20 meters across exploded over Chelyabinsk, Russia. Nobody saw it coming. Around 1,500 people were hurt, most of them by glass from the windows they'd walked over to look out of.

That's the control group. Before I score thirteen threats nobody can count, I score two that astronomers and geologists have been counting for decades. If the model gets those wrong, you're allowed to ignore everything after it.

It got one of them wrong.

# Verdict

Measure the right asteroid and my control group's order flips, or at least ties. Which disaster I chose to measure mattered more than any dial in the formula.

# Why Control Group

Test an instrument on a known sample before you measure unknowns. Asteroids and supervolcanoes are the only two threats with long, dull, countable records.

# Two Seat Record

## Supervolcanoes

**Reference event**: Oruanui eruption (Taupō, New Zealand) about 26,500 years ago, ejecting roughly 1,170 km³ (VEI 8) of material and forming Lake Taupō.

**Probability**: 10 yrs = 0.06%; 50 yrs = 0.29%; 100 yrs = 0.59%

**Death Equivalent(low/mode/high)**: 6.5/8/9.0 

**Reversibility**: 2 

**Onset speed**: 3

**Tractability**: 1

**Neglectedness**: 5

**Evidence Quality**: 5

**References**: 
- [High-impact Low-probability Events: Exposure to Potential Large-magnitude Explosive Volcanic Eruptions](https://www.sciencedirect.com/science/article/pii/S2213305426000172) 
- [Risk of Volcano Catastrophe ‘a Roll of the Dice’, Say Experts](https://www.cam.ac.uk/research/news/risk-of-volcano-catastrophe-a-roll-of-the-dice-say-experts)
- [The Global Magnitude–frequency Relationship for Large Explosive Volcanic Eruptions](https://www.sciencedirect.com/science/article/abs/pii/S0012821X17306519?via%3Dihub)
- [Volcanic Winter and Pandemic Pandemonium](https://pursuit.unimelb.edu.au/articles/volcanic-winter-and-pandemic-pandemonium)

## Asteroids

**Reference event**: Chicxulub impact (Yucatán Peninsula, Mexico), about 66 million years ago, estimated at roughly 10 km, striking at around 64,000 km/h and forming Chicxulub crater.

**Probability**: 10 yrs = 0.00001%; 50 yrs = 0.00005%; 100 yrs = 0.0001%

**Death Equivalent(low/mode/high)**: 9/9.5/9.9 

**Reversibility**: 5 

**Onset speed**: 1

**Tractability**: 2

**Neglectedness**: 3 

**Evidence Quality**: 5

**References**:
- [Double Asteroid Redirection Test (DART)](https://science.nasa.gov/mission/dart/)
- [How Do Scientists Calculate the Probability That an Asteroid Could Hit Earth?](https://theconversation.com/how-do-scientists-calculate-the-probability-that-an-asteroid-could-hit-earth-249834)
- [Humanity extinction by asteroid impact](https://www.sciencedirect.com/science/article/pii/S0016328722000337)
- [Meteoroids, Meteors, and the Near-Earth Object Impact Hazard](https://link.springer.com/article/10.1007/s11038-007-9219-6)
- [Near-Earth Object Surveyor](https://www.jpl.nasa.gov/missions/near-earth-object-surveyor/)
- ['Planet Killer' Asteroids Pose No Threat to Earth for at Least 1,000 Years — but Smaller Rocks Could Still Be a Problem](https://www.livescience.com/space/asteroids/planet-killer-asteroids-pose-no-threat-to-earth-for-at-least-1000-years-but-smaller-rocks-could-still-be-a-problem) 
- [Sentry: Earth Impact Monitoring](https://cneos.jpl.nasa.gov/sentry/vi.html)
- [The Danger from Asteroid Impact](https://atlas.fallingstar.com/danger.php)
 

# Can This Test Fail?

Here's the problem with my own test. For these two seats I didn't estimate p. I copied it from the record. A model that copies the record and then "matches" it hasn't passed anything. It's grading its own homework.

So the test has to sit somewhere the model can lose. I picked my tightest uncertainty setting. Evidence quality 5, the best rating I allow, means σ = 0.25 on log₁₀ p. In plain terms: I claim the true rate is within a factor of about 2 either way, 80% of the time.

If that's honest, independent estimates of the same rate should land inside that band.

For supervolcanoes, Rougier et al. (2018) put VEI 8 eruptions at about one every 17,000 years. Mason et al. (2004) estimated 1.4 to 22 per million years, which is one every 45,000 to 714,000 years. The closest end of the older range sits [1.7] σ from the newer estimate. The far end is [6.5] σ away.

For asteroids, I used one Chicxulub-class impact every 20 million years. The figure usually cited is [one every 100 million], [2.8] σ away. It gets worse: surveys have already found [nearly every] near-Earth object that big, and none of them is headed here. The geological rate answers "how often has this happened?" It's the wrong answer to "how likely is it in my lifetime?"

The best data on Earth disagrees with itself by up to 40×. My best uncertainty setting allows about 2×.

# Results

Control group, 100-year horizon, 10,000 draws
Median (90% interval), log10 units

               Risk              Priority
Supervolcano   4.75 (3.65–5.86)  4.75 (3.65–5.86)
Asteroid 10km  3.50 (2.98–4.03)  3.25 (2.73–3.78)
Gap            —                 1.49 (0.28–2.73)

Asteroid ranks higher in 2.0% of runs.

The supervolcano's Risk and Priority are identical because its two lever scores cancel out (T = 1, N = 5).

*N.B.*: default weights are 1.

## What drives the gap

Probability (log p)         +3.8   favors supervolcano
Severity + all four dials   −2.3   favors asteroid
Net gap                     +1.5   ≈ 30× at the median

# Same Evidence Opposite Levers

I expected this section to be easy. Both seats have the best data on the board, and one has a lever. In 2022, NASA flew DART into a small moon called Dimorphos and changed its orbit. Nobody has a plan for a supervolcano.

Then I checked the sizes. Dimorphos is about 160 meters across. My reference event is 10 kilometers, roughly 240,000 times the mass. DART proves we can nudge a city-killer. It proves nothing about a dinosaur-killer.

At that scale, the lever that works is the boring one: looking. Surveys have catalogued [nearly all] near-Earth objects that big. That lever has already been pulled, and its effect shows up as a lower p, not a higher T.

So the honest score is T = 2–3 for asteroids and T = 1 for supervolcanoes. The levers still differ, just by less than the headline version claimed.

In 98 of every 100 runs, the supervolcano outranks the asteroid, by about 30× at the median. Almost none of that comes from the levers. The dials I built for tractability and neglectedness move the score by a quarter of a unit. Probability moves it by almost four, and severity pushes back by two. On this table, how often something happens and how bad it gets decide nearly everything. That's either correct or the first thing I'll fix in November.

# Crux Box

To disagree, you'd have to believe that the spread between published supervolcano estimates is noise rather than real uncertainty, and that a model should trust the tighter estimate.

# Model Lmpact

No change to the 13 seats; none of them is rated EQ5. σ_EQ5 goes on the v1.1 list for Nov 13, 2027, along with a check of whether EQ4 is too tight as well.

# Under the Hood

10,000 draws in numiqo's Monte Carlo calculator, seed 20261220 (committed before the run). log₁₀ p ~ Normal, d ~ Triangular, R/O/T/N fixed integers. Intervals are 90% (numiqo's default). The model export and results are in the repo. A Python version that anyone can rerun will follow by Dec 27, and this post will be updated with a dated line when it does.

Strip out the modifiers and the asteroid's median works out to about 3,000 deaths-equivalent per century. NASA's impact-hazard numbers put the average at around 100,000, most of it from rocks a few kilometers wide, not the one that killed the dinosaurs. I picked the famous event and missed most of the danger.

# Known Weaknesses
1. Supervolcano d. Author-judged, source pending.