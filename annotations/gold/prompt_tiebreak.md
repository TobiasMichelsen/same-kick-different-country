You are resolving disagreements between three human annotators who coded Reddit r/Techno posts and comments with the coding guide below. For each tie, the three annotators did not reach a majority on one code (`boundary` or `stance`).

For each tie:
1. Read the unit (and its parent text, for context only: code only what the unit itself says).
2. Pick the label that best follows the coding guide.
3. You MUST choose one of the "allowed answers" for that tie: these are the labels the annotators actually gave. Do not invent a new label.

Answer with ONE CSV code block and nothing else, with exactly 40 rows plus the header, in the same order as the ties:

```csv
unit_id,code,gold,reason
c_xxxx,boundary,include,"one short sentence referring to the guide"
```

<coding_guide>
## 4. Codes

### `genre_relevant`: does the unit say anything about music as music or genre?
| Value | Use when | Example |
|---|---|---|
| `1` | It describes, classifies, compares, recommends or judges music, sound, genres, subgenres, artists' styles or scenes *in terms of their music* | "That's not techno, it's trance at 140" |
| `0` | Logistics, drama, jokes, personal stories, door policy, ticketing, people's behaviour, with nothing said about the music | "Berghain bouncers are random, just try again" |

When in doubt: if a reader learns anything about *what the music is or should be*, use `1`.

### `genre_labels`: which genre or subgenre names does the unit use?
List every genre or subgenre named, in lower case, using these normalised forms where they fit:
`techno`, `hard techno`, `schranz`, `industrial`, `minimal`, `dub techno`, `acid`,
`detroit techno`, `hypnotic`, `melodic techno`, `peak time`, `hardgroove`, `ambient`,
`ebm`, `trance`, `house`, `tech house`, `edm`, `gabber`/`hardcore`, `electro`, `breaks`.
Anything else: write it as used (e.g. `sludge techno`). Leave empty if none.
Don't include artist or label names here.

### `boundary`: does the unit draw a line around a genre?
| Value | Use when | Example |
|---|---|---|
| `include` | Claims something belongs to a genre | "Hardgroove is techno, period" |
| `exclude` | Claims something does *not* belong | "Melodic techno is just trance rebranded" |
| `contested` | Raises the question or presents both sides without settling it | "Is Artbat techno or trance? Feels like both" |
| `none` | No such claim | — |

If a unit both includes X and excludes Y, use `exclude`. Exclusion is the rarer and more
informative claim. Note both in `notes`.

### `criteria`: what does the unit use to define or judge the music? (multi)
| Value | Meaning | Cue words |
|---|---|---|
| `tempo` | Speed or BPM | "140+", "too slow", "BPM" |
| `rhythm` | Kick, groove, 4/4, percussion | "four to the floor", "rolling", "the kick" |
| `sound` | Timbre, texture, production, instruments | "distorted", "303", "dubby", "melodic leads" |
| `mood` | Feeling or atmosphere | "dark", "hypnotic", "euphoric", "cheesy" |
| `history` | Origins, lineage, "the roots" | "Detroit", "the 90s", "Underground Resistance" |
| `place` | A city, country or venue as defining a sound | "Berlin sound", "Tbilisi", "Berghain techno" |
| `authenticity` | Real vs fake, underground vs commercial, "selling out" | "commercial", "TikTok techno", "real heads" |
| `function` | What the music does in a club or on the dancefloor | "peak time", "warm-up", "for the afterhours" |
| `reference` | Defines the music by pointing to artists, labels or tracks | "Basically Surgeon / Downwards" |
| `other` | Anything else; explain in `notes` | — |

Code every criterion the unit *uses*, not just names. Leave empty if `genre_relevant = 0`.

### `stance`: the unit's attitude toward the genre, subgenre or style it discusses
`positive`, `negative`, `mixed`, `neutral`. If it discusses several, code the one in
`genre_labels` it says the most about and note the rest.

### `places`: places connected to the music or scene
Cities, countries, regions or venues mentioned *in connection with music or a scene*
(e.g. `berlin;tresor`). Not places that are only travel logistics. Use lower case and `;`.

### `artists`: DJs, producers and live acts named
Every artist the unit names: DJs, producers, live acts, duos and collectives
(e.g. `Ben Sims;Alarico;Underground Resistance`). Not labels, clubs, festivals or
Reddit users. Code this **for every unit, even when `genre_relevant = 0`**: names in
drama threads are useful too, e.g. for linking to Discogs.

- Use the canonical spelling the tool suggests. Aliases map to the main name
  (`Hawtin` → `Richie Hawtin`, `Plastikman` → `Richie Hawtin`).
- Names not in the list: write them as in the text, keeping capitalisation.
- The tool shows names it found in the text as dashed chips: click one to add it, or press
  <kbd>A</kbd> to add them all. **Check them:** the matching is by spelling, so a word like
  "Function" or "Regis" can be a false hit.
- To add a name to the suggestion list, edit `annotations/artists_curated.txt` and run
  `python src/02_annotation/03_build_artist_list.py`.

### `notes`
Free text: sarcasm, uncertainty, quotes worth citing in the report, codebook problems.
</coding_guide>

## The 40 ties

### Tie 1
- unit_id: c_otxzrkh
- code: boundary
- post title: Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)
- parent text (context only, do not code it): [post] Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)
- labels given by the three annotators: include; none; exclude
- allowed answers: exclude | include | none

Unit to code:
"""
I fundamentally disagree; the magic of techno isn't the destination but the journey. That's why it flourishes without drops or climaxes but can steadily continue on and on - this is why to me 2hrs is the bare minimum for a DJ set, that barely gives them any time to tell their story.

I also don't see the patterns you describe in "underground" techno being adversarial between producers and listeners. People put out music, some less in vogue with the current trends, some people listen to it. I really don't think there's an underlying meta, rather you're seeing patterns where there are none.

If you personally have "lost the magic" with techno, well that's your experience and there's nothing wrong with that at all.
"""

### Tie 2
- unit_id: c_otysjo4
- code: boundary
- post title: Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)
- parent text (context only, do not code it): [post] Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)
- labels given by the three annotators: include; none; (left blank)
- allowed answers: include | none

Unit to code:
"""
There are different modes of listening though. At a party, I'll often get into the visceral aspect of techno. The bass alone is enough to keep me entranced for hours. It's all about the frequencies.   
  
With some artists the music will be more interesting and less body-focused, so I'd go into analytical mode, kind of splitting up the sounds in my head, then focusing on the dynamic between them, de- and reconstruct a track, switching the 'scope' of my attention across the track etc.

Other times it's all about the groove and the rhythm, like that 'unstoppable train' feeling that carries energy and momentum. 

Listening at home on headphones or speakers, I'll often revert to what I call 'listening techno' (the likes of Rrose, Stanislav Tolkachev etc.), the stuff that doesn't need a big system to still be interesting. That listening mode cuold be analytical, or more having a background vibe and atmosphere. 

The playing with expectations is a part of it, but not the main thing for me. One of the reasons I like techno so much, is because of what happens 'in between' the sounds. Often, you hear an interaction between sounds, and your brain will 'create' something that's not actually there, it's in the sum of the parts. Maybe it's some tonal qualities of a drum that turn into a melody in your head. [RA had a great piece with Rrose a while ago where she put this into words very well:](https://ra.co/features/3619)

>"The thing I can compare it to is an LED sign. When you see an LED sign with scrolling text from a distance, you just see these words moving. But if you get up close to it, you see each light is just flashing off and on at a certain rate. Nothing's moving, it's just a bunch of lights flashing. When you step away, you have this illusion of movement.  
  
There's something similar happening here and that's something that I also try and achieve in techno—finding those interactions where you step back and you're hearing something that's not really there. You brain is making connections to things that are emerging from the culmination of other elements.  
  
For me, that's a very interesting philosophical question about existence. If you hear something as the result of the combination of things, is that something that really exists or is that an illusion? Maybe everything we experience in the world is somehow a culmination of elements that emerge from other things. That's a really profound area to explore for me."
"""

### Tie 3
- unit_id: c_oty45sh
- code: boundary
- post title: Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)
- parent text (context only, do not code it): But I think all techno has drops, if we define it by tensions and release. It's just that it's much slower and subtler in "proper techno".
- labels given by the three annotators: include; none; exclude
- allowed answers: exclude | include | none

Unit to code:
"""
That’s a different kind of drop though. The commercial drop is like the constant dopamine release as watching TikToks or reels has.

For you, it seems to me, techno has an expiry date. (As you said it can only last so long).

For me, and probably more followers of this subreddit, it’s music that evolves. Those slight changes is what keeps the genre going, and keeping it “underground”. Not that it’s the goal, but it keeps it interesting for me.
"""

### Tie 4
- unit_id: c_o876lsu
- code: boundary
- post title: Do you really know Techno Music?
- parent text (context only, do not code it): [post] Do you really know Techno Music?
- labels given by the three annotators: include; none; (coded the unit as not about the music)
- allowed answers: include | none

Unit to code:
"""
Check out Matthew Herbert as Wishmountain (his track „radio“ is legendary. Other names include sieben, Regis, function, Sandwell District, Basic Channel, James Ruskin, Donato Dozzy, Neel, Leo Annibaldi (Italian pioneer like Italian Jeff mills in sort of ways), CJ Bolland and his pivotal album „the 4th sign“, Speedy J, Steve Rachmad aka Sterac, Maurizio, DJ Pete aka Substance, Efdemin, Oscar Mulero, Exium, Christian Wünsch, Reeko aka Architectural, Luke Slater aka Planetary Assault Systems, Sleeparchive, DJ Rush, Mike Banks, Drexciya, Fanon Flowers, Radial, Bas Mooy, Head Front Panel, Frequency, Robert Hood etc.
"""

### Tie 5
- unit_id: c_ounjsz4
- code: boundary
- post title: respectfully - why?
- parent text (context only, do not code it): [post] respectfully - why?
- labels given by the three annotators: include; none; contested
- allowed answers: contested | include | none

Unit to code:
"""
Because there are subgenres of techno which can sound very different from one another
"""

### Tie 6
- unit_id: c_ounkzd6
- code: boundary
- post title: respectfully - why?
- parent text (context only, do not code it): Because there are subgenres of techno which can sound very different from one another
- labels given by the three annotators: include; none; (left blank)
- allowed answers: include | none

Unit to code:
"""
Yep. I like them all but I can understand people who for example don't like industrial techno. Some people just don't like it hard lol.
"""

### Tie 7
- unit_id: c_ouo2rz6
- code: boundary
- post title: respectfully - why?
- parent text (context only, do not code it): i see your point - let me try to explain what I'm about. theres techno, and its classic subgenres like hardtechno, industrial, minimal, melodic, schranz, etc - but when it comes to "just techno" in general, I've witnessed people/DJs claiming that, what they play, is "the only true and right techno".…
- labels given by the three annotators: (left blank); none; (coded the unit as not about the music)
- allowed answers: none

Unit to code:
"""
In the end some of it is subjective as with some (sub)genres the differences are very minimal.

I wouldn’t focus too much on what others say and don’t get too offended or disturbed by it. It’s just an opinion and some are just too defensive or easily attacked.

Play what you want to play as a dj. But also understand that some people come for a specific genre and don’t want to go from minimal to schranz or whatever. You get my point.

It’s all just opinions, take it a little bit more light hearted. What’s real is up to you.
"""

### Tie 8
- unit_id: c_ouo8dz1
- code: boundary
- post title: respectfully - why?
- parent text (context only, do not code it): Why not both? Best techno DJs are playing an arch in their sets. Theres no light without darkness.
- labels given by the three annotators: exclude; none; (coded the unit as not about the music)
- allowed answers: exclude | none

Unit to code:
"""
Could be, depends what I’m expecting. But then it would be a horror/comedy and that’s what I wanted.

When I go to an industrial party, I expect industrial, not minimal. I don’t want both.
"""

### Tie 9
- unit_id: c_ouporqf
- code: boundary
- post title: respectfully - why?
- parent text (context only, do not code it): [post] respectfully - why?
- labels given by the three annotators: (coded the unit as not about the music); none; include
- allowed answers: include | none

Unit to code:
"""
“Techno is Parliament and Kraftwerk stuck in an elevator”

Sadly a lot of you noobs and yn havent listened to either, and it shows!! 

💯
"""

### Tie 10
- unit_id: c_o17k94a
- code: boundary
- post title: how did you get into techno genre?
- parent text (context only, do not code it): [post] how did you get into techno genre?
- labels given by the three annotators: (coded the unit as not about the music); none; (left blank)
- allowed answers: none

Unit to code:
"""
Somehow it was the first album I ever owned that I picked out by myself at 4 years old. My mom took me to a Christian music shop and told me to pick out whatever looked best and I picked Dubnobasswithmyheadman by Underworld. I had absolutely no context at all for what this music was or how people listened to it. I wouldnt find out until my teenage years that that was dub techno. I just remember listening to it because it was so interesting and unlike anything id ever heard anywhere else. It kind of planted a seed and then years later in my early teens I would rediscover dance music and go full in for life.
"""

### Tie 11
- unit_id: c_o17lnrh
- code: boundary
- post title: how did you get into techno genre?
- parent text (context only, do not code it): [post] how did you get into techno genre?
- labels given by the three annotators: (left blank); none; include
- allowed answers: include | none

Unit to code:
"""
Came to techno from some kind of french "electronica" music : N'to, Worakls, Joachim Pastor. Really enjoyed this genre, and also some commercial house music such as Oliver Heldens, then Solomun ...
The flip really started with some "friendly" techno such as Maceo Plex, or Tale of Us (back when it was less melodic, less "visuals driven").
Then some mesmerizing sets by Laurent Garnier and I kept drifting into it.
"""

### Tie 12
- unit_id: c_oqhvf2y
- code: boundary
- post title: I just played a 9-hour set at Stereo Montreal and wanted to share my experience
- parent text (context only, do not code it): Here's the setlist for anyone curious: RINZEN - STEREO MONTREAL 2026 - SET LIST 1. Radiohead — House Of Cards 2. Kollektiv Turmstrasse — Last Day (David August Revision) 3. Leon Vynehall — Midnight On Rainbow Road (Beat Edit) 4. Edward Macfarlane, Disclosure — Defeated No More 5. Four Tet, Burial — …
- labels given by the three annotators: (coded the unit as not about the music); none; (left blank)
- allowed answers: none

Unit to code:
"""
Sasha Get on my Level ❤️‍🔥😍 such an underrated banger
"""

### Tie 13
- unit_id: c_oqitz8u
- code: boundary
- post title: I just played a 9-hour set at Stereo Montreal and wanted to share my experience
- parent text (context only, do not code it): my thoughts exactly
- labels given by the three annotators: include; none; (left blank)
- allowed answers: include | none

Unit to code:
"""
There’s DVS1, Rene Wise in the middle of the track list

I’m a huge techno biased person but this track list ignites nostalgia and makes me really want to know how it all sounded together
"""

### Tie 14
- unit_id: c_oqho7r6
- code: boundary
- post title: I just played a 9-hour set at Stereo Montreal and wanted to share my experience
- parent text (context only, do not code it): cool story but where's techno?
- labels given by the three annotators: (coded the unit as not about the music); include; (left blank)
- allowed answers: include

Unit to code:
"""
Played a good amount of techno, let me share tracklist!
"""

### Tie 15
- unit_id: c_peujgjj
- code: boundary
- post title: DVS1 was incredible but Austin should be ashamed
- parent text (context only, do not code it): You mean the progress that has happened for the last 40 years? The American average is so far from anything that techno is these days that unless something drastic happens you will be listening to john summit for an eternity. The fact that a big part of techno and house came from the US is baffling …
- labels given by the three annotators: (left blank); exclude; (left blank)
- allowed answers: exclude

Unit to code:
"""
No I mean the progress literally since 2020.

Yeah there’s shit music all over the place masquerading as techno but many cities have established and growing scenes of good techno. 

Collectives working hard to provide awesome experiences and great techno to bring people together

New York, Miami, Atlanta, LA, Detroit. It’s a beautiful thing to see.
"""

### Tie 16
- unit_id: c_nmfsu6o
- code: boundary
- post title: What’s next for the techno scene?
- parent text (context only, do not code it): How would you explain that so many good techno artists are now struggling to get any gigs these days if the scene is doing so well?
- labels given by the three annotators: (coded the unit as not about the music); none; (left blank)
- allowed answers: none

Unit to code:
"""
I mean its underground music
"""

### Tie 17
- unit_id: p_1r40o07
- code: boundary
- post title: Best sets that have you itching for the release of tension
- parent text (context only, do not code it): (none - this unit is the post itself)
- labels given by the three annotators: include; none; (left blank)
- allowed answers: include | none

Unit to code:
"""
Best sets that have you itching for the release of tension Hello Techno fans, I'm hoping you can provide me with some good driving sets that have you itching for that release of tension. I'm into modern 140ish techno but im sort of burnt out from some of the more relenting stuff. I'm looking for something where the dj is really playing with emotions and not just pounding the dance floor. Id still like a good bit of energy though. 

Thanks!
"""

### Tie 18
- unit_id: p_1ug8h84
- code: stance
- post title: Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)
- parent text (context only, do not code it): (none - this unit is the post itself)
- labels given by the three annotators: positive; mixed; neutral
- allowed answers: mixed | neutral | positive

Unit to code:
"""
Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis) Don't get me wrong. You can criticize modern commercial techno, while still enjoying the genre as a whole. I'm not claiming the opposite. But I also think that a lot of criticism come from a fundamental misunderstanding about how techno operates. 

Everybody enjoys techno for different reasons, but there is a very neat neurological explanation that connects most of the views. I'd say that techno is by definition controlled chaos; it sounds like tension building going nowhere. Your brain, a prediction making machine, tracks the groove tension and expects some grand resolution that never arrives. This forces your brain to lock onto the groove and stop tracking the rythm, which makes even the most microscopic changes (hi hats opening, the basslines swapping etc.) feel gigantic. One Redditor commented that listening to techno makes him feel like he is trapped in a pleasure loop, which sums this up perfectly. This is why a lot of people say that it mimicks meditation. But speaking from personal experience, this modus operandi is kind of a self fulfiling prophecy, because this unpredictable predictability eventually becomes... predictable. In other words, if techno works by subverting expectations in the course of a mix, this exact subversion becomes an expectation in and of itself in the course of listning to several mixes over months and years. You are no longer surprised, because you start expecting to be surprised.

A few times happened to me recently that I was just standing there at the end of the rave , thinking: "That's it? Did I listen to this wrong? Maybe there's something I've missed. Maybe I was too sober for this mix?". Then it finally dawned on me that there is nothing I missed, I just finally saw through the tricks and the underlying structure of techno by going to so many techno events. The fact that I started trying to enjoy techno analyitically, a genre that works on emotional and subconscious  level (kind of like all music to be honest, lol), means that I was simply trying to squeeze out the enjoyment that was no longer there. It started losing magic. 

The landscape of the underground is thus, in my opinion, a race between ravers, with their adapting pattern seeking, and the producers, who are trying to outsmart them. This explains exactly why people eventually start gravitating more and more towards  more underground and avantgarde techno. What makes a track more underground than others? I'd say it's not in the specific sounds, but the way that producers subvert expectations: off beats, changes happening on beats not divisible by 4, etc. ... The underground is the producers trying to go more meta than the listener's ears, by changing how and when the surprise happens to catch your mind off guard once again. But I think that there is only so many layers to this. At what point does subverting the expectations mean moving from tythm, timing, speed and other tricks, to ontologically a completely different category of change? But at that point, can we still really talk about techno? At that point, what can you get from techno that you can't get from other electronic genres, who've already matured on elements like vocals and melodic appeal? But that's all a speculation from here way beyond my knowledge. The point you can also look at the opposite side of the spectrum at more commercial subgenres from the same vantage point. You might be listening to them and thinking to yourself, how has techno become so shit? Well, maybe it's not that this side of techno is objectively worse, it's just that it's a much more condensed form of the same music you enjoy: more commercial vocals, cheesier texture, more beat deops, more rapid mixes. Less build up, quicker relases of tension. So maybe the explanation lies in the fact that you are standing far above the current trends with your advanced ears, but there are probably even more underground listeners layer above you (or below in this case lol) who look at your favorite subgenre with the same mindset.

Isn't it fascinating how this works so oddly similarly to the way party drugs that fuel the techno magic work? You take them for the first few times, discover the pleasure that you didn't know could possibly exist, and after a while, you catch the trick the chemicals played on you, and they lose their magic. Just like them, techno offers a lot, but such magic can only last so long. Like DVS1 once said, explaining why he supports no phone policy and why he only published 2 mixes on his Soundcloud: "some things are meant to be experienced in the moment". Maybe he didn't just mean it for individual techno parties, but for the genre as a whole.

Thank you for coming to my Ted Talk!
"""

### Tie 19
- unit_id: c_otxxa4g
- code: stance
- post title: Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)
- parent text (context only, do not code it): [post] Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)
- labels given by the three annotators: mixed; negative; neutral
- allowed answers: mixed | negative | neutral

Unit to code:
"""
Its that hard techno shite that's made it become more commericalised /mainstream

But at the same time, what genre isn't commericalised? 

Rap is. RnB is. House is. Drum and bass (unfortunately is)  Grime (If you're from the UK) definitely is, especially in the past 10 years.  

I've noticed Country music is starting to be commericalised in the UK. I mean 4 years ago there's no way you'd get a a Luke Combs tribute act here
"""

### Tie 20
- unit_id: c_otxx447
- code: stance
- post title: Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)
- parent text (context only, do not code it): [post] Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)
- labels given by the three annotators: (left blank); negative; neutral
- allowed answers: negative | neutral

Unit to code:
"""
I didn’t read your whole Ted talk, excuse me.

But you are saying you saw through the tricks of techno feels kind of wrong to me. I think the thing you realized is what “true” techno doesn’t have, is the build-up to this drop most commercial music has, especially EDM music (which includes hard techno (not techno imo)).
"""

### Tie 21
- unit_id: c_otxzrkh
- code: stance
- post title: Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)
- parent text (context only, do not code it): [post] Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)
- labels given by the three annotators: (left blank); positive; (left blank)
- allowed answers: positive

Unit to code:
"""
I fundamentally disagree; the magic of techno isn't the destination but the journey. That's why it flourishes without drops or climaxes but can steadily continue on and on - this is why to me 2hrs is the bare minimum for a DJ set, that barely gives them any time to tell their story.

I also don't see the patterns you describe in "underground" techno being adversarial between producers and listeners. People put out music, some less in vogue with the current trends, some people listen to it. I really don't think there's an underlying meta, rather you're seeing patterns where there are none.

If you personally have "lost the magic" with techno, well that's your experience and there's nothing wrong with that at all.
"""

### Tie 22
- unit_id: c_otxxrri
- code: stance
- post title: Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)
- parent text (context only, do not code it): This is why it's important (as with anything else) to be exposed to and listen to multiple genres beyond that of the "electronic".
- labels given by the three annotators: (left blank); mixed; neutral
- allowed answers: mixed | neutral

Unit to code:
"""
It's not good to listen to only one style of music. The best DJs I know can play multiple styles of music and not just play one style of music. I think that's why I'm much much more into house than techno in my late teens early 20s because there are much more "house" DJs that can span multiple styles of music including techno, soul, disco, funk, jazz...etc I think the template for house allows much more flexibility. The best techno experiences I had were more sensory orientated like DV1 Wall Of Sound
"""

### Tie 23
- unit_id: c_oty8vbq
- code: stance
- post title: Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)
- parent text (context only, do not code it): While I agree with this, I think that techno is very uniquely an inherently fragile and short-lived phenomenon. It works on a very different level than most music, even within the electronic genre. It doesn't work by tickling our analytical brain, but by completely bypassing it. That's why I think t…
- labels given by the three annotators: (coded the unit as not about the music); positive; neutral
- allowed answers: neutral | positive

Unit to code:
"""
It’s been going for 40 years

That’s not weak, nor a subgenre
"""

### Tie 24
- unit_id: c_oty45sh
- code: stance
- post title: Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)
- parent text (context only, do not code it): But I think all techno has drops, if we define it by tensions and release. It's just that it's much slower and subtler in "proper techno".
- labels given by the three annotators: mixed; positive; neutral
- allowed answers: mixed | neutral | positive

Unit to code:
"""
That’s a different kind of drop though. The commercial drop is like the constant dopamine release as watching TikToks or reels has.

For you, it seems to me, techno has an expiry date. (As you said it can only last so long).

For me, and probably more followers of this subreddit, it’s music that evolves. Those slight changes is what keeps the genre going, and keeping it “underground”. Not that it’s the goal, but it keeps it interesting for me.
"""

### Tie 25
- unit_id: c_otyl6p6
- code: stance
- post title: Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)
- parent text (context only, do not code it): [post] Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)
- labels given by the three annotators: neutral; mixed; (left blank)
- allowed answers: mixed | neutral

Unit to code:
"""
i remember when 303s were a new sound, and we would stick our heads inside the speakers, was sure i would never ever grow tired of that sound. then I did.

but that's the key to creativity: not just building on what came before, but *departure*, wildly novel. if you want confirmation and good vibes, go to house music. if you want to somehow get your jaded senses to experience haunted wonder again, find better techno DJs. they probably aren't very big at all.
"""

### Tie 26
- unit_id: p_1rib8at
- code: stance
- post title: Do you really know Techno Music?
- parent text (context only, do not code it): (none - this unit is the post itself)
- labels given by the three annotators: (coded the unit as not about the music); neutral; positive
- allowed answers: neutral | positive

Unit to code:
"""
Do you really know Techno Music? Hey Internet,

 I recently went to a great techno / house record store here in Paris to browse through the music there. I always considered myself a big fan of techno in general and most of the subgenres or similar styles. I also have been going to techno clubs for over 5y now in lots of different places, blablabla...  After spending an hour in the store, I realized that even though I can describe my favorite style and name some big producers like Jeff Mills, Juan Atkins, U. Resistance, or Charlotte de Witte, **I actually didn’t recognize over 80% of the music there**. I'm mostly listening to techno music by playing DJ Sets on YT, SC or wherever but I rarely listen to individual tracks. Is it just me or do you have similar experiences? How many techno artists do you actually know? Since I’m starting to mix a bit just for fun, I obviously want to expand my knowledge of the actual producers behind the music I love. So how do you guys do it? Do you just know your fav labels? Tracklists? Vlogs? RA?
"""

### Tie 27
- unit_id: p_1uj42hd
- code: stance
- post title: respectfully - why?
- parent text (context only, do not code it): (none - this unit is the post itself)
- labels given by the three annotators: negative; neutral; (coded the unit as not about the music)
- allowed answers: negative | neutral

Unit to code:
"""
respectfully - why? genuinely asking, i mean yeah - theres origins in america, and theres origins in germany, but why the hell are we classifying techno so much nowadays? i feel like every set i listen to "needs" to be classified into techno, dark techno, peak time, underground, raw.... what the f happened to...... enjoying techno, whatever the dj makes of it? (i dj myself and i play whatever feels right - am i wrong??)
"""

### Tie 28
- unit_id: c_ounkzd6
- code: stance
- post title: respectfully - why?
- parent text (context only, do not code it): Because there are subgenres of techno which can sound very different from one another
- labels given by the three annotators: neutral; positive; mixed
- allowed answers: mixed | neutral | positive

Unit to code:
"""
Yep. I like them all but I can understand people who for example don't like industrial techno. Some people just don't like it hard lol.
"""

### Tie 29
- unit_id: c_ouo2rz6
- code: stance
- post title: respectfully - why?
- parent text (context only, do not code it): i see your point - let me try to explain what I'm about. theres techno, and its classic subgenres like hardtechno, industrial, minimal, melodic, schranz, etc - but when it comes to "just techno" in general, I've witnessed people/DJs claiming that, what they play, is "the only true and right techno".…
- labels given by the three annotators: (left blank); neutral; (coded the unit as not about the music)
- allowed answers: neutral

Unit to code:
"""
In the end some of it is subjective as with some (sub)genres the differences are very minimal.

I wouldn’t focus too much on what others say and don’t get too offended or disturbed by it. It’s just an opinion and some are just too defensive or easily attacked.

Play what you want to play as a dj. But also understand that some people come for a specific genre and don’t want to go from minimal to schranz or whatever. You get my point.

It’s all just opinions, take it a little bit more light hearted. What’s real is up to you.
"""

### Tie 30
- unit_id: c_ouo8dz1
- code: stance
- post title: respectfully - why?
- parent text (context only, do not code it): Why not both? Best techno DJs are playing an arch in their sets. Theres no light without darkness.
- labels given by the three annotators: (left blank); neutral; (coded the unit as not about the music)
- allowed answers: neutral

Unit to code:
"""
Could be, depends what I’m expecting. But then it would be a horror/comedy and that’s what I wanted.

When I go to an industrial party, I expect industrial, not minimal. I don’t want both.
"""

### Tie 31
- unit_id: c_ouporqf
- code: stance
- post title: respectfully - why?
- parent text (context only, do not code it): [post] respectfully - why?
- labels given by the three annotators: (coded the unit as not about the music); neutral; mixed
- allowed answers: mixed | neutral

Unit to code:
"""
“Techno is Parliament and Kraftwerk stuck in an elevator”

Sadly a lot of you noobs and yn havent listened to either, and it shows!! 

💯
"""

### Tie 32
- unit_id: c_o17ihoa
- code: stance
- post title: how did you get into techno genre?
- parent text (context only, do not code it): [post] how did you get into techno genre?
- labels given by the three annotators: (left blank); positive; (coded the unit as not about the music)
- allowed answers: positive

Unit to code:
"""
Mostly Detroit Techno and UK Techno. Underground Resistance, Drexciya, B12, Stasis, Nuron. Any many more from the 92-96 time period that I like the most. Some acts from Belgium like CJ Bolland and some from The Netherlands like Terrace to name a few.
"""

### Tie 33
- unit_id: c_o193qan
- code: stance
- post title: how did you get into techno genre?
- parent text (context only, do not code it): that's fine, not everybody has to get it, clubs are crowded enough already.
- labels given by the three annotators: (left blank); positive; neutral
- allowed answers: neutral | positive

Unit to code:
"""
Preach! Not everyone understands house music. It's a spiritual thing, a body thing, a soul thing
"""

### Tie 34
- unit_id: c_oqhvf2y
- code: stance
- post title: I just played a 9-hour set at Stereo Montreal and wanted to share my experience
- parent text (context only, do not code it): Here's the setlist for anyone curious: RINZEN - STEREO MONTREAL 2026 - SET LIST 1. Radiohead — House Of Cards 2. Kollektiv Turmstrasse — Last Day (David August Revision) 3. Leon Vynehall — Midnight On Rainbow Road (Beat Edit) 4. Edward Macfarlane, Disclosure — Defeated No More 5. Four Tet, Burial — …
- labels given by the three annotators: (coded the unit as not about the music); positive; neutral
- allowed answers: neutral | positive

Unit to code:
"""
Sasha Get on my Level ❤️‍🔥😍 such an underrated banger
"""

### Tie 35
- unit_id: c_oqho7r6
- code: stance
- post title: I just played a 9-hour set at Stereo Montreal and wanted to share my experience
- parent text (context only, do not code it): cool story but where's techno?
- labels given by the three annotators: (coded the unit as not about the music); neutral; (left blank)
- allowed answers: neutral

Unit to code:
"""
Played a good amount of techno, let me share tracklist!
"""

### Tie 36
- unit_id: c_peukzyv
- code: stance
- post title: DVS1 was incredible but Austin should be ashamed
- parent text (context only, do not code it): [post] DVS1 was incredible but Austin should be ashamed
- labels given by the three annotators: mixed; (coded the unit as not about the music); (left blank)
- allowed answers: mixed

Unit to code:
"""
It's a tragedy that the birthplace of practically all dance music is so hostile to it's artists.

I've seen many interviews with guys like Kevin Saunderson, Mills, Damier etc who were playing to small obscure rooms in the US and suddenly being booked to come to the UK & across Europe. Being completely shocked that when they turned up they were treated like heroes playing to thousands who knew their records inside out. Was mind blowing for them.
"""

### Tie 37
- unit_id: c_pezcp41
- code: stance
- post title: DVS1 was incredible but Austin should be ashamed
- parent text (context only, do not code it): [post] DVS1 was incredible but Austin should be ashamed
- labels given by the three annotators: (coded the unit as not about the music); neutral; (left blank)
- allowed answers: neutral

Unit to code:
"""
Austin is a tech bro rufus dufus college frat market. This happens with every major dj that isn’t commercial mainstream blah blah. 

Austin is literally the worst scene for good music. I’ve been to shows that would be sold out in la or nyc and the rooms are dead. No dancing no soul just phones and chatter. It’s an epidemic of no rhythm having white people especially men who are cerebrally inclined about why this or that are monumental but 0 physical response to the music. They know it’s world renowned and all the quantitative info in regard this or that dj or act buy they lack the soul and rhythm to respond to it in an authentic and appropriate manner. 

TLDR anywhere where straight white males dominant the dance floor you will have this phenomenon occur.
"""

### Tie 38
- unit_id: c_nmfrqx9
- code: stance
- post title: What’s next for the techno scene?
- parent text (context only, do not code it): [post] What’s next for the techno scene?
- labels given by the three annotators: (coded the unit as not about the music); neutral; (left blank)
- allowed answers: neutral

Unit to code:
"""
Back to 2000’s techno trance for what I’ve seen
"""

### Tie 39
- unit_id: p_1r40o07
- code: stance
- post title: Best sets that have you itching for the release of tension
- parent text (context only, do not code it): (none - this unit is the post itself)
- labels given by the three annotators: positive; mixed; neutral
- allowed answers: mixed | neutral | positive

Unit to code:
"""
Best sets that have you itching for the release of tension Hello Techno fans, I'm hoping you can provide me with some good driving sets that have you itching for that release of tension. I'm into modern 140ish techno but im sort of burnt out from some of the more relenting stuff. I'm looking for something where the dj is really playing with emotions and not just pounding the dance floor. Id still like a good bit of energy though. 

Thanks!
"""

### Tie 40
- unit_id: c_o5afps8
- code: stance
- post title: Best sets that have you itching for the release of tension
- parent text (context only, do not code it): [post] Best sets that have you itching for the release of tension
- labels given by the three annotators: (coded the unit as not about the music); positive; mixed
- allowed answers: mixed | positive

Unit to code:
"""
ANNĒ x SHDW. It's not to be missed, a great set [ https://on.soundcloud.com/Fph7yU1vXRMA2Jbwlg ](https://on.soundcloud.com/Fph7yU1vXRMA2Jbwlg)
"""
