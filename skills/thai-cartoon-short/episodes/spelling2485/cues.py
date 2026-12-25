# เสียงบรรยากาศต่อบรรทัดพูด แล้วตามด้วยเอฟเฟกต์เฉพาะจังหวะ: hit(ชื่อ, วินาที, ความดัง) ; SH["s05"] = เวลาเริ่มช็อต
BED = [{"pad": .15}, {"murmur": .09, "pad": .10, "wind": .05}, {"murmur": .09, "pad": .10}, {"pad": .14, "fan": .04}, {"pad": .15}, {"pad": .15}, {"pad": .14, "fan": .05},
       {"murmur": .08, "pad": .12}, {"pad": .15}, {"pad": .17, "wind": .08}, {"pad": .14, "fan": .05}, {"pad": .16, "murmur": .05}, {"pad": .16, "murmur": .06}]
# CUES
hit("chime", .2, .4); hit("boom", 1.95, .8)
for t in (SH["s05"] + .95, SH["s05"] + 2.1, SH["s14"] + .8, SH["s17"] + .02, SH["s17"] + 1.99, SH["s17"] + 3.15): hit("coin", t, .25)
for t in (SH["s11"], SH["s11"] + 1.15, SH["s11"] + 2.3, SH["s11"] + 3.24): hit("boom", t + .02, .6)
for t in (SH["s07"] + .05, SH["s08"] + .1, SH["s25"] + .55, SH["s25"] + 1.1, SH["s26"] + .05): hit("paper", t, .55)
for t in (19.95, 20.3, 22.25, 34.04, 34.84, 35.64): hit("chime", t, .22)
for t in (SH["s07"] + .9, SH["s27"] + .12): hit("stamp", t, .8)
for t in (SH["s18"] + .2 + .48 * i for i in range(10)): hit("steps", t, .12)
hit("chime", SH["s29"] + .1, .35)
