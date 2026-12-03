# TCID50 Assay — Educational Video Script

_25 scenes · Reed–Muench method · bench-tech / grad audience_


> Narration as fed to the voiceover (technical terms spelled phonetically for the TTS, e.g. "T C I D fifty", "ten to the minus six").


## Introduction

**Scene 01.** Welcome. In this guide, we'll walk through the T C I D fifty assay, the fifty percent tissue culture infectious dose, from first principles all the way to a fully worked titer calculation using the Reed and Muench method. This is a practical, bench level walkthrough aimed at anyone quantifying infectious virus in cell culture.

**Scene 02.** T C I D fifty is an endpoint dilution assay. Its job is to measure how much infectious virus is in a sample. Unlike a plaque assay, which counts individual plaques, T C I D fifty doesn't require your virus to form countable plaques under an overlay. That makes it the method of choice for viruses that spread diffusely, lyse cells without discrete plaques, or simply don't plaque well. The trade off, the result is a statistical estimate, the dilution at which half of your inoculated cultures become infected, not a direct particle count.

**Scene 03.** Here's the core idea. You take your virus, make a series of ten fold dilutions, and add each dilution to replicate wells of cells. At high virus concentrations, every well gets infected. At extreme dilutions, no well does. Somewhere in between is a transition zone. The T C I D fifty is the dilution predicted to infect exactly fifty percent of the wells. Because infection at the endpoint is probabilistic, we use statistics, not a ruler, to find that fifty percent point.

**Scene 04.** What are you actually scoring in each well? Cytopathic effect, or C P E, the visible damage a virus does to the cell monolayer. Depending on the virus, that means cell rounding, shrinkage, and detachment; the formation of syncytia, where cells fuse into giant multinucleated masses; granular, refractile cells; or outright lysis that clears the monolayer. The key: you need a healthy, even monolayer as your baseline so that any departure from it is unmistakable. A well is scored positive if it shows C P E, and negative if the monolayer looks like your uninfected control.


## Setup

**Scene 05.** Before you start, assemble everything. You'll need a healthy, low passage cell line permissive to your virus; growth and maintenance media, the maintenance medium usually with reduced or no serum; your virus stock on ice; sterile ninety six well flat bottom plates; a separate plate or tube rack for preparing dilutions; calibrated single and multichannel pipettes with plenty of sterile filter tips; and an inverted microscope for reading. Work in a biosafety cabinet at the containment level your virus requires.

**Scene 06.** Your cells make or break this assay. Seed them so that at the time of reading they form a healthy monolayer that is roughly eighty to ninety percent confluent, crowded enough to show clear C P E, but not so overgrown that the sheet detaches on its own and fakes a positive. Use a consistent cell number across the whole plate; uneven seeding is a hidden source of scatter in your endpoints. Many labs pre-seed plates the day before, or add cells and virus together on the same day, depending on the virus.

**Scene 07.** Plan your plate map before you pipette. A common layout runs each ten fold dilution down the columns and uses the rows as replicates. More replicates per dilution means a tighter, more reproducible endpoint. Eight to ten replicates is typical, and more is better. Always reserve a set of wells as cell only controls that receive no virus. These controls must stay perfectly healthy; if they show C P E, something is wrong, toxicity, contamination, or a sick culture, and the run is invalid.


## Dilution & plating

**Scene 08.** Now the serial dilution. Label your tubes from ten to the minus one down to ten to the minus eight. To make each step, transfer a fixed volume of virus into nine times that volume of diluent. For example, zero point five milliliters of virus into four point five milliliters of medium gives a ten fold dilution. Take from that tube to make the next, and so on down the series. Each step reduces the virus concentration by a factor of ten.

**Scene 09.** This is where titers are won or lost, so technique matters. Change your pipette tip at every single dilution step. Carrying virus on the outside of a tip inflates every downstream dilution. Mix each tube thoroughly by pipetting up and down several times before moving on, but avoid making foam. Work from the most concentrated tube to the most dilute, never the reverse. And keep your virus and diluent cold to preserve titer. A sloppy dilution series produces a beautiful looking but completely wrong number.

**Scene 10.** Transfer your dilutions onto the cells. Using a multichannel pipette, add an equal, fixed volume of each dilution, commonly zero point one milliliters per well, into its replicate wells. A good habit is to inoculate from the most dilute to the most concentrated; that way, if a tiny bit of carryover occurs, it biases from clean toward dirty rather than contaminating your clean high dilutions. Don't forget to leave your cell control wells virus free.

**Scene 11.** Let the virus adsorb and the infection develop. Depending on your protocol, you may incubate the inoculum on the cells for an adsorption period and then add maintenance medium, or simply incubate the plates as set up. Then hold the plates at thirty seven degrees in five percent C O two and wait. The incubation time is virus specific. It can be two or three days for a fast, lytic virus, or a week or more for a slow one. Read when your C P E is well developed but before your cell controls start to deteriorate on their own.


## Reading the plate

**Scene 12.** Reading day. Under the inverted microscope, examine every well and score it as positive or negative for C P E. First, confirm your cell controls are clean and healthy, that's your negative reference. Then score systematically, one dilution at a time. Be consistent about your threshold: decide what counts as a positive well, for instance, any unmistakable C P E, and apply it the same way to every well. If you can, have a second person read a subset blind to reduce bias.

**Scene 13.** Here's a typical result from a plate with ten replicates per dilution. The most concentrated dilutions infect every well. As you move to higher dilutions, the number of positive wells falls, passing through the transition zone, until the most dilute columns show no infection at all. These raw counts, positives out of total at each dilution, are the only numbers the Reed and Muench calculation needs.


## Reed–Muench

**Scene 14.** Now we calculate the endpoint with the Reed and Muench method. The trick behind it is to pool information from neighboring dilutions by accumulating your counts. Infected wells are summed cumulatively from the most dilute end upward, because a well infected at a high dilution would also have been infected at every lower dilution. Non infected wells are summed cumulatively from the most concentrated end downward, by the same logic in reverse.

**Scene 15.** Applying that to our data gives the cumulative columns you see here. For each dilution, we now have a cumulative count of infected and of non infected cultures. From those two running totals, we compute the cumulative ratio, infected over the total, and express it as a percentage. This percentage is a much smoother, more stable estimate of infectivity at each dilution than the raw well counts alone.

**Scene 16.** Scan down the percent infected column and find where it crosses fifty percent. In our example, the ten to the minus six dilution is fifty seven point one percent infected, just above fifty, while the next dilution, ten to the minus seven, drops to twelve point five percent, well below fifty. The true fifty percent endpoint therefore lies between these two dilutions. Reed and Muench lets us estimate exactly where, using a proportionate distance.

**Scene 17.** The proportionate distance, or P D, tells us how far between the two bracketing dilutions the fifty percent point falls. The formula is: the percentage just above fifty, minus fifty, divided by the percentage just above fifty minus the percentage just below fifty. Plugging in our numbers: fifty seven point one minus fifty, over fifty seven point one minus twelve point five. That's seven point one divided by forty four point six, which equals approximately zero point one six.

**Scene 18.** Now combine. The highest dilution giving more than fifty percent infection is ten to the minus six, so its index is six. Add the proportionate distance times the log of the dilution factor, and since we used ten fold dilutions, that log is one. Six plus zero point one six times one gives six point one six. So the virus must be diluted ten to the six point one six to reach the fifty percent endpoint. That is a T C I D fifty of ten to the six point one six per inoculated volume.

**Scene 19.** Convert that to a titer per milliliter. We inoculated zero point one milliliters into each well, so to express the titer per milliliter we multiply by ten, that is, we add one to the log. Ten to the six point one six becomes ten to the seven point one six T C I D fifty per milliliter, which is roughly one point four times ten to the seventh infectious doses per milliliter. Always state the titer with its units and the method used.

**Scene 20.** You can approximate plaque forming units from T C I D fifty. Because of the Poisson statistics of infection, one T C I D fifty corresponds on average to about zero point seven P F U. The factor is zero point six nine. So our titer of ten to the seven point one six T C I D fifty per milliliter is roughly one times ten to the seventh P F U per milliliter. Treat this as an estimate for comparison, not as a substitute for an actual plaque assay.


## Best practice

**Scene 21.** A few habits that consistently tighten your results. Pre-warm your media to avoid cold shocking the cells. Pipette calmly and consistently, your dilution accuracy is the single largest source of error. Run enough replicates; the endpoint sharpens as replicates increase. Include a known positive control virus of established titer so you can tell an assay problem from a sample problem. And back-titrate your actual inoculum when precision matters, to confirm the dose you really delivered.

**Scene 22.** And the pitfalls that quietly ruin runs. Reusing tips between dilutions, the classic carryover error. Confluent monolayers so overgrown that they slough off and mimic C P E. Media toxicity or p H drift misread as infection. Reading too late, after the cell controls have started dying. Edge well evaporation skewing the outer columns, fill surrounding wells with sterile liquid to buffer against it. And inconsistent C P E scoring between operators. Guard against each of these and your titers become reproducible.

**Scene 23.** Before you trust any number, check your controls. Cell only wells must be clean, they validate that your cells and media are healthy. A positive control of known titer should land within an expected range, that validates the assay itself. And where possible, a back titration of the delivered inoculum confirms your dilutions were accurate. If any control fails, the titer is not reportable, no matter how clean the test wells look.


## Recap

**Scene 24.** Let's recap the whole workflow. Prepare a healthy, even monolayer. Make careful ten fold serial dilutions, changing tips every step. Inoculate replicate wells and include cell controls. Incubate until C P E is well developed. Score every well positive or negative. Build the cumulative Reed and Muench table, find the dilutions bracketing fifty percent, compute the proportionate distance, and read off the T C I D fifty. Then express it per milliliter with its units.

**Scene 25.** That's the T C I D fifty assay, end to end. Done carefully, with clean controls, disciplined pipetting, and consistent scoring, it gives you a robust, reproducible measure of infectious virus titer. Document your plate maps and raw well scores alongside the final number, work at the appropriate biosafety level, and your results will stand up to scrutiny. Thanks for watching.
