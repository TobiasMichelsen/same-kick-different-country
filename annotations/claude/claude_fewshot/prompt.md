<!--
Run metadata (not part of the prompt; fill in when the run is made)
- Model id: claude-sonnet-5-5
- Date of run: YYYY-MM-DD
- Coding guide: annotations/annotation_guide.md as of 2026-11-17 (decision log empty at that point)
- Session: fresh session, no project files or earlier conversation available to the model
- Examples: gold labels of the 10 shared posts (160 units), annotations/gold/gold.csv; artists from `artists_union`.
  Filled in by src/02_annotation/05_build_claude_prompt.py
- Posts coded: the 25 `claude` posts (400 units), in annotations/claude/claude_fewshot/input/batch_1..5.csv, one batch per message
Everything below the line "PROMPT START" is pasted unchanged into the session.
-->

PROMPT START
------------

# Task

You are an annotator for a research project on how people talk about techno. The research
question is: **How do people define techno and its subgenres, and where do they draw the
line between what is and isn't techno?** The material is posts and comments from the
subreddit r/Techno. Your annotations are compared with those of three human annotators, so
follow the coding guide below exactly and do not invent codes or values.

You will receive the units to code as a CSV. A unit is either a post (`unit_type = post`,
title + body) or one of its top comments (`unit_type = comment`). For each unit, fill in the
code columns as described below.

**Code only what the unit itself says.** `parent_text` (the text a comment replies to) and
`post_title` are given for context only. Do not code views that appear only in the parent or
the thread. You cannot open links: if a post is only an image or a video, code the text you
have.

## Codes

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

## Decision log

Add rules here as they come up in the pilot and during coding:

| Date | Case | Decision |
|---|---|---|
| | | |

# Examples

Below are coded examples: all units of 10 posts, coded with the guide above. The labels are
the agreed version of three human annotators. Use them to see how the guide is applied in
practice, especially where the line falls between values (`genre_relevant` 0 vs 1,
`boundary` none vs include/exclude, `stance` neutral vs mixed). Do not copy labels from the
examples to the units you code: code each unit on its own text.

The examples have the input columns (`unit_id,post_title,parent_text,text`) followed by the
labels. Empty means "not applicable" (e.g. no `boundary` or `stance` when
`genre_relevant = 0`).

```csv
unit_id,post_title,parent_text,text,genre_relevant,genre_labels,boundary,criteria,stance,places,artists
p_1ug8h84,"Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)",,"Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis) Don't get me wrong. You can criticize modern commercial techno, while still enjoying the genre as a whole. I'm not claiming the opposite. But I also think that a lot of criticism come from a fundamental misunderstanding about how techno operates. 

Everybody enjoys techno for different reasons, but there is a very neat neurological explanation that connects most of the views. I'd say that techno is by definition controlled chaos; it sounds like tension building going nowhere. Your brain, a prediction making machine, tracks the groove tension and expects some grand resolution that never arrives. This forces your brain to lock onto the groove and stop tracking the rythm, which makes even the most microscopic changes (hi hats opening, the basslines swapping etc.) feel gigantic. One Redditor commented that listening to techno makes him feel like he is trapped in a pleasure loop, which sums this up perfectly. This is why a lot of people say that it mimicks meditation. But speaking from personal experience, this modus operandi is kind of a self fulfiling prophecy, because this unpredictable predictability eventually becomes... predictable. In other words, if techno works by subverting expectations in the course of a mix, this exact subversion becomes an expectation in and of itself in the course of listning to several mixes over months and years. You are no longer surprised, because you start expecting to be surprised.

A few times happened to me recently that I was just standing there at the end of the rave , thinking: ""That's it? Did I listen to this wrong? Maybe there's something I've missed. Maybe I was too sober for this mix?"". Then it finally dawned on me that there is nothing I missed, I just finally saw through the tricks and the underlying structure of techno by going to so many techno events. The fact that I started trying to enjoy techno analyitically, a genre that works on emotional and subconscious  level (kind of like all music to be honest, lol), means that I was simply trying to squeeze out the enjoyment that was no longer there. It started losing magic. 

The landscape of the underground is thus, in my opinion, a race between ravers, with their adapting pattern seeking, and the producers, who are trying to outsmart them. This explains exactly why people eventually start gravitating more and more towards  more underground and avantgarde techno. What makes a track more underground than others? I'd say it's not in the specific sounds, but the way that producers subvert expectations: off beats, changes happening on beats not divisible by 4, etc. ... The underground is the producers trying to go more meta than the listener's ears, by changing how and when the surprise happens to catch your mind off guard once again. But I think that there is only so many layers to this. At what point does subverting the expectations mean moving from tythm, timing, speed and other tricks, to ontologically a completely different category of change? But at that point, can we still really talk about techno? At that point, what can you get from techno that you can't get from other electronic genres, who've already matured on elements like vocals and melodic appeal? But that's all a speculation from here way beyond my knowledge. The point you can also look at the opposite side of the spectrum at more commercial subgenres from the same vantage point. You might be listening to them and thinking to yourself, how has techno become so shit? Well, maybe it's not that this side of techno is objectively worse, it's just that it's a much more condensed form of the same music you enjoy: more commercial vocals, cheesier texture, more beat deops, more rapid mixes. Less build up, quicker relases of tension. So maybe the explanation lies in the fact that you are standing far above the current trends with your advanced ears, but there are probably even more underground listeners layer above you (or below in this case lol) who look at your favorite subgenre with the same mindset.

Isn't it fascinating how this works so oddly similarly to the way party drugs that fuel the techno magic work? You take them for the first few times, discover the pleasure that you didn't know could possibly exist, and after a while, you catch the trick the chemicals played on you, and they lose their magic. Just like them, techno offers a lot, but such magic can only last so long. Like DVS1 once said, explaining why he supports no phone policy and why he only published 2 mixes on his Soundcloud: ""some things are meant to be experienced in the moment"". Maybe he didn't just mean it for individual techno parties, but for the genre as a whole.

Thank you for coming to my Ted Talk!",1,techno,include,rhythm;sound;mood,mixed,,DVS1
c_otxucu7,"Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","[post] Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","This is why it's important (as with anything else) to be exposed to and listen to multiple genres beyond that of the ""electronic"". ",0,,,,,,
c_otxwukr,"Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","[post] Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","Out of all the music I'm interested in, Techno, is by far, the most curious to me. It's a lot of, ""why do I even like this shit"" moments followed immediately by, ""oh, this is amazing...""

Techno is so different from all other genres because it does a lot with so little. I always said, techno heads have the best imaginations because we experience ""simple"" music in a different way. We don't ""hear"" the repetition, we experience music visually. At least, that's my take.",1,techno,none,rhythm;sound;mood,positive,,
c_otxxa4g,"Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","[post] Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","Its that hard techno shite that's made it become more commericalised /mainstream

But at the same time, what genre isn't commericalised? 

Rap is. RnB is. House is. Drum and bass (unfortunately is)  Grime (If you're from the UK) definitely is, especially in the past 10 years.  

I've noticed Country music is starting to be commericalised in the UK. I mean 4 years ago there's no way you'd get a a Luke Combs tribute act here",1,hard techno,none,,negative,,
c_otxx447,"Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","[post] Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","I didn’t read your whole Ted talk, excuse me.

But you are saying you saw through the tricks of techno feels kind of wrong to me. I think the thing you realized is what “true” techno doesn’t have, is the build-up to this drop most commercial music has, especially EDM music (which includes hard techno (not techno imo)).",1,edm;hard techno;techno,exclude,authenticity,negative,,
c_oty3ko3,"Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","[post] Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)",The techno sub is the funniest music sub I visit. ,0,,,,,,
c_otxzrkh,"Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","[post] Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","I fundamentally disagree; the magic of techno isn't the destination but the journey. That's why it flourishes without drops or climaxes but can steadily continue on and on - this is why to me 2hrs is the bare minimum for a DJ set, that barely gives them any time to tell their story.

I also don't see the patterns you describe in ""underground"" techno being adversarial between producers and listeners. People put out music, some less in vogue with the current trends, some people listen to it. I really don't think there's an underlying meta, rather you're seeing patterns where there are none.

If you personally have ""lost the magic"" with techno, well that's your experience and there's nothing wrong with that at all.",1,techno,none,rhythm;mood,positive,,
c_otxxrri,"Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","This is why it's important (as with anything else) to be exposed to and listen to multiple genres beyond that of the ""electronic"".","It's not good to listen to only one style of music. The best DJs I know can play multiple styles of music and not just play one style of music. I think that's why I'm much much more into house than techno in my late teens early 20s because there are much more ""house"" DJs that can span multiple styles of music including techno, soul, disco, funk, jazz...etc I think the template for house allows much more flexibility. The best techno experiences I had were more sensory orientated like DV1 Wall Of Sound ",1,house;techno,none,,mixed,,dsv1;DVS1
c_otyjcpa,"Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","Also, why can't some of you just enjoy the music without turning it into your personality. I'm not a tourtist because I have different opinion. Who the fuck are you? Let other people have opinions on it.","Your opinions are incorrect and you are misinformed, please don’t trash my genre and my scene based on your own ignorance, lack or research, or limited participation time. ",0,,,,,,
c_oty8vbq,"Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","While I agree with this, I think that techno is very uniquely an inherently fragile and short-lived phenomenon. It works on a very different level than most music, even within the electronic genre. It doesn't work by tickling our analytical brain, but by completely bypassing it. That's why I think t…","It’s been going for 40 years

That’s not weak, nor a subgenre",1,,none,,positive,,
c_otxwpd9,"Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","This is why it's important (as with anything else) to be exposed to and listen to multiple genres beyond that of the ""electronic"".",Yeah so often forget to listen to other genres of music and then get really burnt out with techno.,0,,,,,,
c_otxzeu2,"Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","[post] Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","techno isn‘t getting commerzialized. Some of it is. And always has been since very short after its inception. The actual thing has been chugging and is here to stay. It‘s not only the music, but the party, the people and most importantly the dance. All those other knickknacks, the crossover genres, the outfits, the sex, the led screens all that stuff comes and goes, but during the short 15 years I had with it until now, the true stuff always persisted",0,,,,,,
c_otysjo4,"Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","[post] Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","There are different modes of listening though. At a party, I'll often get into the visceral aspect of techno. The bass alone is enough to keep me entranced for hours. It's all about the frequencies.   
  
With some artists the music will be more interesting and less body-focused, so I'd go into analytical mode, kind of splitting up the sounds in my head, then focusing on the dynamic between them, de- and reconstruct a track, switching the 'scope' of my attention across the track etc.

Other times it's all about the groove and the rhythm, like that 'unstoppable train' feeling that carries energy and momentum. 

Listening at home on headphones or speakers, I'll often revert to what I call 'listening techno' (the likes of Rrose, Stanislav Tolkachev etc.), the stuff that doesn't need a big system to still be interesting. That listening mode cuold be analytical, or more having a background vibe and atmosphere. 

The playing with expectations is a part of it, but not the main thing for me. One of the reasons I like techno so much, is because of what happens 'in between' the sounds. Often, you hear an interaction between sounds, and your brain will 'create' something that's not actually there, it's in the sum of the parts. Maybe it's some tonal qualities of a drum that turn into a melody in your head. [RA had a great piece with Rrose a while ago where she put this into words very well:](https://ra.co/features/3619)

>""The thing I can compare it to is an LED sign. When you see an LED sign with scrolling text from a distance, you just see these words moving. But if you get up close to it, you see each light is just flashing off and on at a certain rate. Nothing's moving, it's just a bunch of lights flashing. When you step away, you have this illusion of movement.  
  
There's something similar happening here and that's something that I also try and achieve in techno—finding those interactions where you step back and you're hearing something that's not really there. You brain is making connections to things that are emerging from the culmination of other elements.  
  
For me, that's a very interesting philosophical question about existence. If you hear something as the result of the combination of things, is that something that really exists or is that an illusion? Maybe everything we experience in the world is somehow a culmination of elements that emerge from other things. That's a really profound area to explore for me."" ",1,techno,none,rhythm;sound;mood,positive,,Rrose;Stanislav Tolkachev
c_otxyab7,"Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","While I agree with this, I think that techno is very uniquely an inherently fragile and short-lived phenomenon. It works on a very different level than most music, even within the electronic genre. It doesn't work by tickling our analytical brain, but by completely bypassing it. That's why I think t…",This is a weak take. You could say that about literally any genre or subgenre. ,0,,,,,,
c_oty45sh,"Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","But I think all techno has drops, if we define it by tensions and release. It's just that it's much slower and subtler in ""proper techno"".","That’s a different kind of drop though. The commercial drop is like the constant dopamine release as watching TikToks or reels has.

For you, it seems to me, techno has an expiry date. (As you said it can only last so long).

For me, and probably more followers of this subreddit, it’s music that evolves. Those slight changes is what keeps the genre going, and keeping it “underground”. Not that it’s the goal, but it keeps it interesting for me.",1,techno,none,rhythm;authenticity,mixed,,
c_otyl6p6,"Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","[post] Techno might be becoming more commercialized, but you also might start experiencing genre fatigue without realizing it (alanysis)","i remember when 303s were a new sound, and we would stick our heads inside the speakers, was sure i would never ever grow tired of that sound. then I did.

but that's the key to creativity: not just building on what came before, but *departure*, wildly novel. if you want confirmation and good vibes, go to house music. if you want to somehow get your jaded senses to experience haunted wonder again, find better techno DJs. they probably aren't very big at all.",1,house,none,sound;mood,mixed,,
p_1rib8at,Do you really know Techno Music?,,"Do you really know Techno Music? Hey Internet,

 I recently went to a great techno / house record store here in Paris to browse through the music there. I always considered myself a big fan of techno in general and most of the subgenres or similar styles. I also have been going to techno clubs for over 5y now in lots of different places, blablabla...  After spending an hour in the store, I realized that even though I can describe my favorite style and name some big producers like Jeff Mills, Juan Atkins, U. Resistance, or Charlotte de Witte, **I actually didn’t recognize over 80% of the music there**. I'm mostly listening to techno music by playing DJ Sets on YT, SC or wherever but I rarely listen to individual tracks. Is it just me or do you have similar experiences? How many techno artists do you actually know? Since I’m starting to mix a bit just for fun, I obviously want to expand my knowledge of the actual producers behind the music I love. So how do you guys do it? Do you just know your fav labels? Tracklists? Vlogs? RA?

",1,house;techno,none,,positive,paris,Charlotte de Witte;Jeff Mills;Juan Atkins;U. Resistance;Underground Resistance
c_o86bnyj,Do you really know Techno Music?,[post] Do you really know Techno Music?,"It’s a big world of music out there. I think I can recognise thousands of artists and labels after years of digging, and that’s still barely the surface.

If you recognise every single thing in a record store, it’s probably a boring store!",0,,,,,,
c_o86gvsg,Do you really know Techno Music?,[post] Do you really know Techno Music?,"The more music you “know,” the more you realize how much music you don’t know.",0,,,,,,
c_o86yyor,Do you really know Techno Music?,[post] Do you really know Techno Music?,I don't even know the names of my own tracks.,0,,,,,,
c_o86oz0e,Do you really know Techno Music?,[post] Do you really know Techno Music?,"„…favourite producers like Jeff Mills, Juan Atkins, UR and Charlotte de Witte“

This has to be satire, right? 

This is the equivalent of listing your favourite sports guys and then listing Muhammad Ali, Diego Maradona, Michael Jordan and the guy who got second place at Takeshi‘s Castle in 2007 lol",0,,,,,,Charlotte de Witte;Jeff Mills;Juan Atkins;Underground Resistance
c_o86hg70,Do you really know Techno Music?,[post] Do you really know Techno Music?,I don’t really even follow djs anymore. I just scour discogs for records released by labels that have released other stuff I like.,0,,,,,,
c_o86md6k,Do you really know Techno Music?,[post] Do you really know Techno Music?,"Learn about labels. When you learn about as many labels and sub labels as you can, you can figure out where they fit into the spectrum of genres. You'll then notice which producers traverse which labels and subgenres and figure out what you like and find new tunes. 
Figuring out producer pseudonyms and previous productions is massively valuable too.
It's all about the record labels IMO",0,,,,,,
c_o87p27v,Do you really know Techno Music?,- Socrates,"""Always keep diggin' yo""

\- Plato",0,,,,,,
c_o871jl6,Do you really know Techno Music?,"„…favourite producers like Jeff Mills, Juan Atkins, UR and Charlotte de Witte“ This has to be satire, right? This is the equivalent of listing your favourite sports guys and then listing Muhammad Ali, Diego Maradona, Michael Jordan and the guy who got second place at Takeshi‘s Castle in 2007 lol","God forbid one decides what music they like. If OP wants to like Jeff Mills AND Charlotte de Witte, good for them- more music to enjoy, it is not a sin, just a preference, can we stop being so dramatic?",0,,,,,,Charlotte de Witte;Jeff Mills
c_o88stgq,Do you really know Techno Music?,I don't even know the names of my own tracks.,"Next level: A producer friend of mine once Shazam:ed his own track while out clubbing! 

So he likes his own music, confirmed & good to know!",0,,,,,,
c_o86zp72,Do you really know Techno Music?,"It’s a big world of music out there. I think I can recognise thousands of artists and labels after years of digging, and that’s still barely the surface. If you recognise every single thing in a record store, it’s probably a boring store!","Yep, similar - there’s so much stuff out there, you’ll never know it all. 

But that’s half the fun :)
",0,,,,,,
c_o876lsu,Do you really know Techno Music?,[post] Do you really know Techno Music?,"Check out Matthew Herbert as Wishmountain (his track „radio“ is legendary. Other names include sieben, Regis, function, Sandwell District, Basic Channel, James Ruskin, Donato Dozzy, Neel, Leo Annibaldi (Italian pioneer like Italian Jeff mills in sort of ways), CJ Bolland and his pivotal album „the 4th sign“, Speedy J, Steve Rachmad aka Sterac, Maurizio, DJ Pete aka Substance, Efdemin, Oscar Mulero, Exium, Christian Wünsch, Reeko aka Architectural, Luke Slater aka Planetary Assault Systems, Sleeparchive, DJ Rush, Mike Banks, Drexciya, Fanon Flowers, Radial, Bas Mooy, Head Front Panel, Frequency, Robert Hood etc.",1,,none,,positive,,Architectural;Bas Mooy;Basic Channel;Christian Wünsch;CJ Bolland;DJ Pete;DJ Rush;Donato Dozzy;Drexciya;Efdemin;Exium;Fanon Flowers;Frequency;Function;Head Front Panel;James Ruskin;Jeff Mills;Leo Anibaldi;Luke Slater;Matthew Herbert;Maurizio;Mike Banks;Neel;Oscar Mulero;Radial;Reeko;Regis;Robert Hood;Sandwell District;Sieben;Sleeparchive;Speedy J;Steve Rachmad
c_o87oosc,Do you really know Techno Music?,"The more music you “know,” the more you realize how much music you don’t know.",- Socrates,0,,,,,,
c_o86xhm3,Do you really know Techno Music?,"„…favourite producers like Jeff Mills, Juan Atkins, UR and Charlotte de Witte“ This has to be satire, right? This is the equivalent of listing your favourite sports guys and then listing Muhammad Ali, Diego Maradona, Michael Jordan and the guy who got second place at Takeshi‘s Castle in 2007 lol","Why? I like them all and have been active in the scene for a long time so I'm very acquainted with purism.

My hot tip for OP is Luke Slater. I think his catalog is very high quality and his last album was outstanding.

Dave Angel is still underrated.

I also miss Oliver Ho, less of a profile now but was creating some beguiling textures early on.

I find it interesting how the discourse around business techno focuses so much on women lol.",1,techno,none,authenticity,mixed,,Dave Angel;Luke Slater;Oliver Ho
c_o86zjzi,Do you really know Techno Music?,"Why? I like them all and have been active in the scene for a long time so I'm very acquainted with purism. My hot tip for OP is Luke Slater. I think his catalog is very high quality and his last album was outstanding. Dave Angel is still underrated. I also miss Oliver Ho, less of a profile now but w…",Dave Angel had God tier status for a few years between 92-96. Good times!,1,,none,history,positive,,Dave Angel
c_o86e8f7,Do you really know Techno Music?,[post] Do you really know Techno Music?,"Even long time dj's rarely know the names of every record they encounter or every little substyle of subgenres. You may know quite a bit but there's just too much to know everything. When I look for records online I do not know probably 20% or 30% of the producers or labels I come across and I've been doing this for 20 years. I think in general dj's do tend to have deeper understanding of their chosen genre than most fans but it's not due to one group being more dedicated than the other. It's a function of how each interacts with the scene and the knowledge they pick up along the way. In some ways fans are probably a lot more knowledgeable than the dj's are. Each is best in the area they spend a lot of time on. For dj's that's music. For fans it's probably performers, dancing, events, the culture and things like that. ",0,,,,,,
p_1uj42hd,respectfully - why?,,"respectfully - why? genuinely asking, i mean yeah - theres origins in america, and theres origins in germany, but why the hell are we classifying techno so much nowadays? i feel like every set i listen to ""needs"" to be classified into techno, dark techno, peak time, underground, raw.... what the f happened to...... enjoying techno, whatever the dj makes of it? (i dj myself and i play whatever feels right - am i wrong??)",1,techno,contested,history,neutral,,
c_ounjsz4,respectfully - why?,[post] respectfully - why?,Because there are subgenres of techno which can sound very different from one another ,1,techno,include,,neutral,,
c_ounjj4c,respectfully - why?,[post] respectfully - why?,You sound like you need to get off media and just enjoy the music. I’ve never heard anyone making such silly claims :-),0,,,,,,
c_ounkk9o,respectfully - why?,[post] respectfully - why?,"When I go to a movie, and expecting a comedy, and it turns out to be a horror. I’d be rather disappointed.",0,,,,,,
c_ounkgvd,respectfully - why?,[post] respectfully - why?,"Isn't it a comment about gatekeeping and marketing?

Techno is in its essence a movement routed in punk origins - anti-establishment music of an electronic kind. ",1,punk;techno,include,history,neutral,,
c_ounw1w8,respectfully - why?,"thats why there is the ""classic"" subgenres, like hard techno, industrial techno, minimal techno etc - you wouldn't go to a schranz event and expect melodic techno, would you?",Maybe you need to reclassify your question. Because you just did exactly what’s the whole point of genres and what it seems you are disturbed by.,0,,,,,,
c_ounkzd6,respectfully - why?,Because there are subgenres of techno which can sound very different from one another,Yep. I like them all but I can understand people who for example don't like industrial techno. Some people just don't like it hard lol. ,1,industrial techno,include,,positive,,
c_ount83y,respectfully - why?,Yep. I like them all but I can understand people who for example don't like industrial techno. Some people just don't like it hard lol.,Which is totally fine. I don't like a lot of music. It's just annoying when people are pretentious about it.,0,,,,,,
c_ouprm1w,respectfully - why?,"thats right, theres subgenres like hardtechno, industrial, schranz or melodic techno - my point is, who decides what is ""the only real techno""? since, in my opinion, there is no ""real"" or ""unreal"" techno.","Many will argue that the original version from the late ’80s (i.e., Detroit techno) is the only “real” one. However, other subgenres that can also be classified as techno developed early on in the U.S., Belgium and Germany, parallel with the Detroit guys.

The whole issue is quite complex, and the only real answer is that it’s a matter of opinion.",1,detroit techno;techno,contested,history;authenticity,neutral,belgium;detroit;germany,
c_ounz12z,respectfully - why?,"i feel like you eventually misunderstood my point - i am enjoying all kinds of electronic music, i just dislike the gatekeeping some people pursue, as if they are to decide what is ""real"" techno and what is not. and there is a lot of them, spread all throughout the internet - at least, that's my imp…","Are you trying to gate keep what people say on the internet? ;-) Just ignore it, it’s easily done. ",0,,,,,,
c_ouoc84e,respectfully - why?,"That's on you, and on the DJ. If someone has a musical breadth of a paper sheet, I don't listen to.",What’s your actual point right now?,0,,,,,,
c_ouodtlh,respectfully - why?,"Mills is full of it, not everything is techno, obviously.",You think Mills doesn't know that? Sometimes the obvious doesn't need to be spelled out because you expect the listener to have a modicum of intelligence and understanding.,0,,,,,,
c_ounrdtd,respectfully - why?,[post] respectfully - why?,"the Mills quote is explaining the philosophical foundation of detroit techno, whereas people claiming to make ‘the only real techno’ is more of a contemporary debate about who gets to carry that torch today ",0,,,,,,Jeff Mills
c_ouo2rz6,respectfully - why?,"i see your point - let me try to explain what I'm about. theres techno, and its classic subgenres like hardtechno, industrial, minimal, melodic, schranz, etc - but when it comes to ""just techno"" in general, I've witnessed people/DJs claiming that, what they play, is ""the only true and right techno"".…","In the end some of it is subjective as with some (sub)genres the differences are very minimal.

I wouldn’t focus too much on what others say and don’t get too offended or disturbed by it. It’s just an opinion and some are just too defensive or easily attacked.

Play what you want to play as a dj. But also understand that some people come for a specific genre and don’t want to go from minimal to schranz or whatever. You get my point.

It’s all just opinions, take it a little bit more light hearted. What’s real is up to you.",1,schranz,none,,neutral,,
c_ouo8dz1,respectfully - why?,Why not both? Best techno DJs are playing an arch in their sets. Theres no light without darkness.,"Could be, depends what I’m expecting. But then it would be a horror/comedy and that’s what I wanted.

When I go to an industrial party, I expect industrial, not minimal. I don’t want both.",1,industrial,exclude,,neutral,,
c_ouporqf,respectfully - why?,[post] respectfully - why?,"“Techno is Parliament and Kraftwerk stuck in an elevator”

Sadly a lot of you noobs and yn havent listened to either, and it shows!! 

💯",1,,include,,neutral,,Kraftwerk;Parliament
p_1qkkld3,how did you get into techno genre?,,"how did you get into techno genre? hi i listen to techno from time to time which i would have never imagined 5 years ago since i only listened to commercial music from usa.

I thought about how and looked back on my music route, and initially i came across some summer mix &house music (kygo type) and it went on like house->tech house ->(melodic) techno->hard techno(schranz for example)->abstract techno(not sure of the specific genre, but i am referring to the style of dj ben klock, deep bass with subtle sounds in the background) 

Then i came to wonder, is this like a typical music route as in how one gets into techno music or the order can be different in any way? House music as a gateway ..?",1,abstract techno;hard techno;house;melodic techno;tech house;techno,none,sound,positive,,Ben Klock;Kygo
c_o17jlur,how did you get into techno genre?,[post] how did you get into techno genre?,"Prodigy, Underworld, Basement Jaxx, Daft Punk",0,,,,,,Basement;Daft Punk;Jaxx;The Prodigy;Underworld
c_o180fwu,how did you get into techno genre?,[post] how did you get into techno genre?,At the age of 35 taking MDMA for the second time in my life and having my mind blew by Len Faki.,0,,,,,,Len Faki
c_o17ihoa,how did you get into techno genre?,[post] how did you get into techno genre?,"Mostly Detroit Techno and UK Techno. Underground Resistance, Drexciya, B12, Stasis, Nuron. Any many more from the 92-96 time period that I like the most. Some acts from Belgium like CJ Bolland and some from The Netherlands like Terrace to name a few.",1,,none,,positive,belgium,B12;CJ Bolland;Drexciya;Nuron;Stasis;Terrace;Underground Resistance
c_o17kwku,how did you get into techno genre?,"Prodigy, Underworld, Basement Jaxx, Daft Punk","Same for me. Then Justice, Ed Banger and the ""fidget house"" stuff and eventually real techno.",0,,,,,,Ed Banger;Justice
c_o17list,how did you get into techno genre?,[post] how did you get into techno genre?,"Thanks to artists like Jeff Mills, Steve Rachmad, Billy Nasty, Dave Clarke in the mid-late 90s.",1,,none,,neutral,,Billy Nasty;Dave Clarke;Jeff Mills;Steve Rachmad
c_o17k94a,how did you get into techno genre?,[post] how did you get into techno genre?,Somehow it was the first album I ever owned that I picked out by myself at 4 years old. My mom took me to a Christian music shop and told me to pick out whatever looked best and I picked Dubnobasswithmyheadman by Underworld. I had absolutely no context at all for what this music was or how people listened to it. I wouldnt find out until my teenage years that that was dub techno. I just remember listening to it because it was so interesting and unlike anything id ever heard anywhere else. It kind of planted a seed and then years later in my early teens I would rediscover dance music and go full in for life.,1,dub techno,none,,positive,,Underworld
c_o17mh88,how did you get into techno genre?,[post] how did you get into techno genre?,"Started with the prodigy , underworld , orbital etc in the 90’s . My mates were into Dave Clarke, Carl Cox , Darren Emerson  , Jeff Mills , Umek , Regis , Surgeon , Beyer & the Swedish guys etc 

Natural journey of discovery from then",0,,,,,,Adam Beyer;Carl Cox;Darren Emerson;Dave Clarke;Jeff Mills;Orbital;Regis;Surgeon;The Prodigy;Umek;underworld
c_o19e904,how did you get into techno genre?,"Prodigy, Underworld, Basement Jaxx, Daft Punk",First Moby Album also very influential for many.,0,,,,,,Moby
c_o17zotl,how did you get into techno genre?,[post] how did you get into techno genre?,"My mom used to play Kraftwerk and a lot of weird new age electronic music while cleaning when I was a child in the very early 90s. As a teen, I got into goth and alternative subcultures and started listening to a lot of synthpop, which later evolved into electroclash and indietronica from the early 2000s. One day while scrolling through Lastfm, I was recommended Dexter by Ricardo Villalobos and my life changed.",1,,none,,positive,,Krafwerk;Ricardo Villalobos
c_o18zn4a,how did you get into techno genre?,I’ve always maintained that it’s hard to ‘get’ house music and by extension techno without it.,"that's fine, not everybody has to get it, clubs are crowded enough already.",0,,,,,,
c_o193qan,how did you get into techno genre?,"that's fine, not everybody has to get it, clubs are crowded enough already.","Preach! Not everyone understands house music. It's a spiritual thing, a body thing, a soul thing",1,house,none,mood,positive,,
c_o17i8l6,how did you get into techno genre?,[post] how did you get into techno genre?,"Back when techno was the catch-all label for elecronica....


Atomic Babies maybe?


Yves Deruyter?


Jones & Stephenson? 


I dunno how to answer this haha",1,techno,include,history,neutral,,Atomic Babies;Jones & Stephenson;Yves Deruyter
c_o17lnrh,how did you get into techno genre?,[post] how did you get into techno genre?,"Came to techno from some kind of french ""electronica"" music : N'to, Worakls, Joachim Pastor. Really enjoyed this genre, and also some commercial house music such as Oliver Heldens, then Solomun ...
The flip really started with some ""friendly"" techno such as Maceo Plex, or Tale of Us (back when it was less melodic, less ""visuals driven"").
Then some mesmerizing sets by Laurent Garnier and I kept drifting into it.",1,electronica;house;techno,include,,neutral,,Joachim Pastor;Laurent Garnier;Maceo Plex;N'to;Oliver Heldens;solomun;Solumun;Tale Of Us;Worakls
c_o17ly52,how did you get into techno genre?,Techno is mainstream now. You followed exactly the mainstream route. Techno is the new Martin Garix/David Geuetta style. Specially if when you only stick to big names. You basically just followed the crowed,"Depends what kind of techno we’re talking about…
I’m sure you mean hardtechno, schranz, all the tiktok kinds of techno.
But i agree most people that are into techno nowadays followed this route",1,hard techno;schranz;techno;tiktok techno,none,,neutral,,
c_o17nagf,how did you get into techno genre?,tech house and melodic techno also.,Spot on,0,,,,,,
p_1reeb79,Deleted Post from Amelie Lens,,"Deleted Post from Amelie Lens strong post from her, but got deleted 2 mins later",0,,,,,,Amelie Lens
c_o7bvml7,Deleted Post from Amelie Lens,[post] Deleted Post from Amelie Lens,It’s not deleted still there,0,,,,,,
c_o7bwh15,Deleted Post from Amelie Lens,[post] Deleted Post from Amelie Lens,I agree with her 100%,0,,,,,,
c_o7c0tvf,Deleted Post from Amelie Lens,[post] Deleted Post from Amelie Lens,"She’s 100% right.  
Just last weekend at a rave I had to take matters into my own hands and “deal with” a man outside, after he inappropriately and unconsensually kept touching my friend, the *moment* she was left alone for a couple minutes 

I tried to warn the organisers about the guy, *at least* to blacklist him, after they were useless in helping me deal with him,  
and even they didn’t give a fuck or want any details",0,,,,,,
c_o7c0fev,Deleted Post from Amelie Lens,[post] Deleted Post from Amelie Lens,Good for her. Perfectly stated. ,0,,,,,,
c_o7d26bk,Deleted Post from Amelie Lens,It’s not deleted still there,"She also did a heartfelt video (in her car, phone attached to a docking station) that she since deleted. Belgian news outlet VRT shared the video (in which she is visibly emotional) on their instagram and all the comments are just men saying she shouldn't be using her phone while driving. As a man myself I say: men are the absolute fucking worst. Be better",0,,,,,,
c_o7c18cb,Deleted Post from Amelie Lens,[post] Deleted Post from Amelie Lens,I absolutely love her. Maybe not her music per se but as a figurehead. And I completely agree. Exploitation is universal and directed everywhere there is potential for power. That’s why she’s also vegan.,0,,,,,,
c_o7drjqh,Deleted Post from Amelie Lens,It’s not deleted still there,"Piggybacking on this for visibility. If you have not heard of Gisèle Pelicot, google it. 

Or you can watch [this amazing interview](https://www.youtube.com/watch?v=wtE9cbwaBnE&t=2s) with Manon Garcia, about that case and the subsequent book Gisèle wrote after the trial.

I commend Amelie for writing that post, I hope it is still there. Rebekah has been talking about it for years, but only a few listen.

We are so, so, so sick and tired of it, in techno or not. It's not enough to say 'not all men' and say you understand. It's not enough to claim you are an ally but stay silent when your good friend is being inappropriate in all kinds of ways.

it's not just Epstein, Diddy, or Weinstein. It's your friend, your neighbour, boss, cousin. It's mega rich, rich, and poor men. All kinds of men. And we are so fucking sick of it.

",0,,,,,,Rebekah
c_o7bzjd0,Deleted Post from Amelie Lens,[post] Deleted Post from Amelie Lens,She ain’t wrong,0,,,,,,
c_o7c9f0j,Deleted Post from Amelie Lens,[post] Deleted Post from Amelie Lens,I am a man. I agree 100%. I was at Amelie Lens' own Exhale night in Fabric around 2018 and the number of men trying to harass my female friend was disgraceful. We had to form a ring around her to stop other men from groping her.,0,,,,,,Amelie Lens
c_o7c2ut8,Deleted Post from Amelie Lens,"She’s 100% right. Just last weekend at a rave I had to take matters into my own hands and “deal with” a man outside, after he inappropriately and unconsensually kept touching my friend, the *moment* she was left alone for a couple minutes I tried to warn the organisers about the guy, *at least* to b…",Organisers who have 'safer space' rules then don't give a fuck when shit like this happens should be banned from hosting events.,0,,,,,,
c_o7bz3d7,Deleted Post from Amelie Lens,[post] Deleted Post from Amelie Lens,"One thing she said resonated so much with me, from a young age women are conditioned to believe that men get away with this. I don’t know any woman that has not experienced a sexual misconduct in some way in her lifetime. I will give you a wild average and say it starts from the age of 12, the first kiss we romanticize? The boy probably went and told everyone we not only kissed but did oral or he touched our boobs… you feel betrayed, you feel violated and the worst part is nobody believes you not even other girls. 

I see so many people saying why this is surfacing so late now, because most definitely all the victims were shamed, silenced, laughed at and ridiculed. I read someone comparing the allegations, saying Odymel only did it to one person. Excuse me??? These type of people are the problem in society",0,,,,,,Odymel
c_o7c2elc,Deleted Post from Amelie Lens,[post] Deleted Post from Amelie Lens,"I love her sm and it pains me to know that she’s also been through this, although it does not come as a surprise to me. I don’t know a single woman in my life that hasn’t been abused in any way by men. 
Fuck this, we deserve better than this shit. Women are asked to “step up” every day, to do the “men’s job” but when we are put in these places, we are reminded as to why we do not “belong there”. Bros love seeing a successful and strong woman be successful and strong as long as she bows to their wants and needs. 

I haven’t gone out to enjoy electronic music in so long because my friends where I now live don’t like it, and I simply do not feel comfortable going alone. Even if I have someone to bring me there and pick me up, I’ll never feel safe to go out just to enjoy my freedom and independence, and listen to some good music. Hell, even with my girlfriends, there’s always a risk.",0,,,,,,
c_o7bvnt2,Deleted Post from Amelie Lens,[post] Deleted Post from Amelie Lens,"Yikes. I feel her. I sure fucking do. 


MEN, DO BETTER. DO THAT CHALLENGE.",0,,,,,,
c_o7byklo,Deleted Post from Amelie Lens,[post] Deleted Post from Amelie Lens,"Good post. As a male I can’t comprehend that people have to go through this kind of thing, or that any man would think it was okay or just a laugh. ",0,,,,,,
c_o7bxwkd,Deleted Post from Amelie Lens,[post] Deleted Post from Amelie Lens,"Not all men, but always a man 😭",0,,,,,,
p_1u3pih7,HÖR - A Different Perspective,,HÖR - A Different Perspective,0,,,,,,
c_or76bvt,HÖR - A Different Perspective,[post] HÖR - A Different Perspective,"That is actually wild. I always assumed that it is being streamed in some club/bar.

With all the lightning setup I would never guess that there is a window in frint of them.

Ok probably the shades and or curtains are probably down but still this is wild",0,,,,,,
c_or7cib2,HÖR - A Different Perspective,[post] HÖR - A Different Perspective,"I feel very let down by the fact there's a window, and its not some kind of techno gimp dungeon ",0,,,,,,
c_or79lsu,HÖR - A Different Perspective,That is actually wild. I always assumed that it is being streamed in some club/bar. With all the lightning setup I would never guess that there is a window in frint of them. Ok probably the shades and or curtains are probably down but still this is wild,"I live around the corner, you can just walk up to the window ",0,,,,,,
c_or70my6,HÖR - A Different Perspective,[post] HÖR - A Different Perspective,I remember some video people filming from the outside dancing. I always thought this room was on the 3rd floor for some reason,0,,,,,,
c_or70o0l,HÖR - A Different Perspective,[post] HÖR - A Different Perspective,"even with these panels, acoustic there must be great. :D",0,,,,,,
c_or7w8ny,HÖR - A Different Perspective,"I feel very let down by the fact there's a window, and its not some kind of techno gimp dungeon",I too am disappointed that it’s not a sex urinal ,0,,,,,,
c_or6y02v,HÖR - A Different Perspective,[post] HÖR - A Different Perspective,Cool.,0,,,,,,
c_or6yl2w,HÖR - A Different Perspective,[post] HÖR - A Different Perspective,This place deserves UNESCO recognition 😄,0,,,,,,
c_or74nm7,HÖR - A Different Perspective,[post] HÖR - A Different Perspective,"The first time I saw a HOR video, I thought ""Why is this dude DJing in a public toilet?"" lol",0,,,,,,
c_or71ydb,HÖR - A Different Perspective,Who cares what type of room it is? It is about the cultural impotance.,"Best typo
",0,,,,,,
c_or6yvsl,HÖR - A Different Perspective,This place deserves UNESCO recognition 😄,It’s a bathroom dude ,0,,,,,,
c_or7ae13,HÖR - A Different Perspective,Yeah. Standing waves all over the place.,techno microwave ,0,,,,,,
c_or8c9xy,HÖR - A Different Perspective,That is actually wild. I always assumed that it is being streamed in some club/bar. With all the lightning setup I would never guess that there is a window in frint of them. Ok probably the shades and or curtains are probably down but still this is wild,In some of the videos you can see the artist wave to the people walking by,0,,,,,,
c_or9t888,HÖR - A Different Perspective,[post] HÖR - A Different Perspective,"As a producer, I want to remind people they hide ID's behind paywalls. Used to delete comments too. They do not own the music being played.",0,,,,,,
c_or70yuk,HÖR - A Different Perspective,"even with these panels, acoustic there must be great. :D",Yeah. Standing waves all over the place.,0,,,,,,
p_1u0eu2j,I just played a 9-hour set at Stereo Montreal and wanted to share my experience,,"I just played a 9-hour set at Stereo Montreal and wanted to share my experience Hey all, Rinzen here!

This past Saturday I had the insane experience to get to play my first All Night Long set at the legendary Stereo Montreal

The set ended up lasting **9 hours & 20 minutes**, finishing at 9:20am in the morning

For those who don’t know, Stereo is widely considered one of the best clubs in the world. It’s been around for nearly 30 years and is renowned for having one of the best sound systems (and dancefloors) in the world

There are a few things that make it special: they don’t serve alcohol, there are no phones on the dancefloor, and the DJs are generally allowed to play as long as they want

This was my third time playing Stereo, but first time doing open-to-close. For weeks leading up to this, I was stressing over how I would be able to survive this set...

To do anything for 8+ hours straight at a high level is no easy task (let alone to be at the helm of one of the most famous clubs in the world)

To make things harder, this was to be my 3rd show in a row of the weekend after playing in Dallas and Toronto

Basically I’d be playing a 9-hour set after having already played two consecutive shows in other cities before even getting there...

But on the night of the show, I got to the venue early, and was greeted by the club owner himself, Tommy, who walked me through the history of the venue

He told me about legendary sets over the years from guys like Danny Tenaglia and John Digweed

He told me about the values behind the club and what Stereo believes in; how it’s one of the few rooms left in the entire world where it feels like you’re still capturing the true rave spirit of the 90s

Hearing his stories set the tone for me: this is a sacred space, a sacred sound system. And here is a real opportunity to do something special with it. To channel my DJ heroes and pull something great out of myself.

**And so the night began...**

I started with Radiohead’s “House of Cards”, one of my favorite songs of all time, and just walked around the room listening to the massive speakers. I’ll never forget hearing the thump of the kick from the song. It was like hearing Radiohead in a totally new way.

I had a moment to myself sitting at the back of the room before the people entered, mentally preparing for the 9 hour journey that was about to unfold

And then the people started filling in. 

One of the first tracks I played was Cubicolor’s classic “Got This Feeling” from 2014. As soon as the crowd heard it coming in, they gave a full ovation for it. I looked over at my friend and thought “wow, this is going to be a really special night”

The first hours flew by seamlessly. I practiced more restraint than I ever have, keeping it below 122BPM and really letting things build gradually

As the hours went by, I felt an intense sense of calm. I wasn’t nervous, I wasn’t worried, I wasn’t thinking at all really. I was totally in my element.

At one point my friend told me it’d already been 4 hours, which blew my mind.

That’s when I started to ramp things up. As soon as I did, I could really hear and feel the crowd responding. That’s one thing about the Montreal/Stereo crowd, they’ll really let you know when you’ve done something special

 At the peak of the night, around 6am, I dropped Tiesto’s legendary remix of Delerium “Silence” (all the way from 2001). All glorious 11 minutes of it. Seeing the absolute euphoria in the room during the breakdown is something I’ll never forget

By 9am I was back to playing house, disco, and melodic. Surprisingly, I didn’t feel tired. In fact, I felt like maybe I could even keep going... 

But at the same time, I felt satiated, like the journey was complete. So I cued one final track: “2night” by Eric Prydz. 

As soon as I transitioned in, I went down to the dancefloor and celebrated with all the people there. Many of whom had been there from the start of the night. 

The set finished at 9:20am. By far the longest DJ I have ever played... 

No tracklist, no sync button, no drugs or alcohol. Just sheer power of will and 15 years of DJ experience.

There is something about Stereo which brings out the best in a DJ. It’s the legacy of the room, the intention behind the space, and the connection with the crowd.

You feel emboldened to take risks. You feel the confidence to play tracks that wouldn’t work in other rooms. You have the stretch of time to really show every side of your artistry. 

Ultimately I think you feel the history of the club, the magic in its walls, and you rise up to meet the challenge. To be the best version of your artist self.

Ultimately it is spaces like this that are the epitome of our culture; these are the spaces we must protect the most.

I want to say thank you to Stereo simply for existing and holding true to their values for so long. And for the opportunities they provide both to artists and fans alike.

Stereo forever.",1,disco;house;melodic,none,function,positive,,Cubicolor;Danny Tenaglia;Eric Prydz;John Digweed;Radiohead;Rinzen;Tiesto
c_oqhomxm,I just played a 9-hour set at Stereo Montreal and wanted to share my experience,[post] I just played a 9-hour set at Stereo Montreal and wanted to share my experience,"Here's the setlist for anyone curious:

RINZEN - STEREO MONTREAL 2026 - SET LIST

1. Radiohead — House Of Cards
2. Kollektiv Turmstrasse — Last Day (David August Revision)
3. Leon Vynehall — Midnight On Rainbow Road (Beat Edit)
4. Edward Macfarlane, Disclosure — Defeated No More
5. Four Tet, Burial — Moth
6. Bongbeck — Winter Sleep (Kalipo Remix)
7. Cubicolor — Got This Feeling
8. Robag Wruhme — Nata Alma (Club Smash Hit Version)
9. Karmon — Feel It
10. Parallel Dance Ensemble — Shopping Cart (Maxxi Soundsystem Remix)
11. Peter Pardeike — Love Supreme (Love Over Entropy Remix)
12. Butch, C. Vogt — Bliss
13. Guy Mantzur, Roy Rosenfeld — Epika
14. Solomun — Zora
15. Tom Bioly — Glitter
16. Joep Mencke — Shelter In The Sky
17. Brian Cid — Saturnio
18. Pan-Pot — Sleepless (Stephan Bodzin Remix)
19. Marino Canal — Her Perfect Sky
20. &ME — Locust
21. Guy Mantzur, Khen — My Golden Cage (Kasper Koman 4AM Remix)
22. Eagles & Butterflies — The Trip
23. Tantum — Vor Augen
24. JUNO (DE), Samm (BE) — Heart Spin
25. Red Axes — Sun My Sweet Sun (Konstantin Sibold Afro Tech Remix)
26. JUNO (DE) — Last Dance
27. Serge Devant — This Moment
28. Kaz James — Footprints
29. Sian Evans, Cypherpunx — Alien (Sebastien Leger Remix)
30. Maceo Plex — Solar Detroit w/ Chantal — The Realm (Acappella)
31. Patrice Bäumel — Surge
32. Jan Blomqvist — The Space In Between (Ben Böhmer Extended Mix)
33. Mike Griego — You Don’t Play
34. Estiva — Mistika
35. Rinzen, Emil Toledo — The Sound of Hope
36. Guy J — Once In A Blue Moon
37. Booka Shade, 8Kays — In White Rooms (2023 Remix)
38. Guy Gerber — What To Do (&ME Remix)
39. Christian Prommer, Johannes Brecht — Voix Grave (Johannes Brecht Version)
40. Eitan Reiter — Fade Away (Guy J Remix)
41. Tomaz, Filterheadz, Hot Since 82 — Sunshine 2025
42. Hot Since 82, Joe T Vannelli — The End feat. Csilla
43. Echonomist — Spirit Receivers
44. James Monro, John Monkman — Pesto Punk
45. Elax — Reaktor
46. Oliver Huntemann, Dubfire — Terra (Joseph Capriati Remix)
47. Woo York — Lose Control
48. Bart Skils — The Sweep
49. Pig&Dan — Growler
50. Marco Demark, Casey Barnes — Tiny Dancer (Deadmau5 Remix)
51. Gregor Tresher — About A Good Place
52. Lane 8 — Higher (Rinzen Remix)
53. Rinzen, Oscar Rodriguez \[DR\] — Finale
54. Josh Wink, Truncate — Be Aware
55. Tony Romera, Crusy — The Unknown
56. Chris Lorenzo, Kah-Lo — In This Bih’
57. Tony Romera — Time To Move
58. NEMSIA, SAIINT — Power
59. Roberto Capuano — Vertigo
60. Heiko Laux, Diego Hostettler — Relentless
61. deadmau5 — Not Exactly (Rinzen Remix)
62. Nelly Furtado — Say It Right (Rinzen Remix)
63. Beswerda — System
64. deadmau5 — Some Kind Of Blue
65. Franky Rizardo — Zero Azucar
66. Konstantin Sibold — Mutter
67. Sasha, Franky Wah — Get On My Level
68. Extrawelt — Murder Ballet
69. Blawan — 993
70. Raxon — Believe In Mi
71. Avision — No Disco
72. Chris Lake, Sammy Virji, RoRo — 925 (Four Tet Remix)
73. Spiller, Sophie Ellis-Bextor — Groovejet (If This Ain’t Love)
74. Delerium — Silence (DJ Tiësto’s In Search Of Sunrise Remix)
75. OceanLab, Above & Beyond — Satellite (Above & Beyond Club Mix)
76. Feral — Hallucinated
77. Rene Wise — Deep Under
78. DVS1 — Black Russian
79. Recondite — Fiery
80. Kas:st — 33.33
81. Michael Mayer — The Solution (Priori Mix)
82. Âme — Asa
83. Mathias Kaden — Liberate Drums (Hiroshi Watanabe Remix)
84. Patrice Bäumel — Glutes
85. Coldplay — Midnight (Jon Hopkins Remix)
86. Halo Varga — Future (Guy J Remix)
87. Maya Jane Coles — What They Say
88. Trance Wax — Rhythm Of The Night
89. Chris Luno — Yes Baby
90. deadmau5 — Brazil (Second Edit)
91. London Grammar — Wasting My Young Years (Henrik Schwarz Remix)
92. Sebastien Leger — Lanarka
93. CamelPhat, Cristoph, Max Milner — Hope (Cristoph Remix)
94. Huminal — Liquid Times (Gai Barone Gaga Extended Remix)
95. Marino Canal — Lost Souls Seeking Comfort
96. Matthew Dekay — Heimreise
97. Joris Voorn — Ringo
98. Mind Against — Love Seeking
99. Miguel Campbell — Something Special
100. Eric Prydz — 2Night",0,,,,,,Blawan;Burial;Disclousure;Dubfire;DVS1;Edward Macfarlane;Feral;Four tet;Jon Hopkins;Joris Voorn;Joseph Capriati;Josh Wink;juno(de);Kollektiv Turmstrasse;Leon Vynehall;pan-pot;Rene Wise;solomun;Stephan Bodzin;Truncate
c_oqhnrhp,I just played a 9-hour set at Stereo Montreal and wanted to share my experience,[post] I just played a 9-hour set at Stereo Montreal and wanted to share my experience,"Spoiled this club is in my city, people really don’t know what they are missing ",0,,,,,,
c_oqhx2k4,I just played a 9-hour set at Stereo Montreal and wanted to share my experience,Is this the whole set? 100 songs in 9 hours?,Whole set yes! I play a lot of 8-10 minute tracks and prefer long blends ,1,,none,,neutral,,
c_oqjl92a,I just played a 9-hour set at Stereo Montreal and wanted to share my experience,You're an absolute legend for sharing this,I don’t believe in hoarding IDs. Give credit to the producers who made the tracks! ,0,,,,,,
c_oqhvuo5,I just played a 9-hour set at Stereo Montreal and wanted to share my experience,"Here's the setlist for anyone curious: RINZEN - STEREO MONTREAL 2026 - SET LIST 1. Radiohead — House Of Cards 2. Kollektiv Turmstrasse — Last Day (David August Revision) 3. Leon Vynehall — Midnight On Rainbow Road (Beat Edit) 4. Edward Macfarlane, Disclosure — Defeated No More 5. Four Tet, Burial — …","so many great songs here -- did you record the set and any plans to release it anywhere? 

",0,,,,,,
c_oqhvf2y,I just played a 9-hour set at Stereo Montreal and wanted to share my experience,"Here's the setlist for anyone curious: RINZEN - STEREO MONTREAL 2026 - SET LIST 1. Radiohead — House Of Cards 2. Kollektiv Turmstrasse — Last Day (David August Revision) 3. Leon Vynehall — Midnight On Rainbow Road (Beat Edit) 4. Edward Macfarlane, Disclosure — Defeated No More 5. Four Tet, Burial — …",Sasha Get on my Level ❤️‍🔥😍 such an underrated banger,1,,none,,positive,,
c_oqhmqaq,I just played a 9-hour set at Stereo Montreal and wanted to share my experience,[post] I just played a 9-hour set at Stereo Montreal and wanted to share my experience,"This is so cool man. Glad you had such an enjoyable experience. What a long set.

Can’t wait to experience that room one day. 

Keep kicking ass dude ",0,,,,,,
c_oqhmz5o,I just played a 9-hour set at Stereo Montreal and wanted to share my experience,[post] I just played a 9-hour set at Stereo Montreal and wanted to share my experience,cool story but where's techno?,0,,,,,,
c_oqholwa,I just played a 9-hour set at Stereo Montreal and wanted to share my experience,[post] I just played a 9-hour set at Stereo Montreal and wanted to share my experience,Literally best club in North America.  Congratulations. ,0,,,,,,
c_oqi0z0j,I just played a 9-hour set at Stereo Montreal and wanted to share my experience,"Here's the setlist for anyone curious: RINZEN - STEREO MONTREAL 2026 - SET LIST 1. Radiohead — House Of Cards 2. Kollektiv Turmstrasse — Last Day (David August Revision) 3. Leon Vynehall — Midnight On Rainbow Road (Beat Edit) 4. Edward Macfarlane, Disclosure — Defeated No More 5. Four Tet, Burial — …","Great to see by your setlist you actually let the tracks play, many other DJ’s who I won’t name would have just crammed in another 50 tracks! Respect my friend.",0,,,,,,
c_oqient2,I just played a 9-hour set at Stereo Montreal and wanted to share my experience,[post] I just played a 9-hour set at Stereo Montreal and wanted to share my experience,Just posting here to say it’s really cool to hear a genuine down to earth story behind the set and how it all went from your POV 👍,0,,,,,,
c_oqhode2,I just played a 9-hour set at Stereo Montreal and wanted to share my experience,"Spoiled this club is in my city, people really don’t know what they are missing",Man I'd be going almost every weekend if I had it in my city! ,0,,,,,,
c_oqi1f0t,I just played a 9-hour set at Stereo Montreal and wanted to share my experience,"Here's the setlist for anyone curious: RINZEN - STEREO MONTREAL 2026 - SET LIST 1. Radiohead — House Of Cards 2. Kollektiv Turmstrasse — Last Day (David August Revision) 3. Leon Vynehall — Midnight On Rainbow Road (Beat Edit) 4. Edward Macfarlane, Disclosure — Defeated No More 5. Four Tet, Burial — …",You're an absolute legend for sharing this,0,,,,,,
c_oqitz8u,I just played a 9-hour set at Stereo Montreal and wanted to share my experience,my thoughts exactly,"There’s DVS1, Rene Wise in the middle of the track list

I’m a huge techno biased person but this track list ignites nostalgia and makes me really want to know how it all sounded together",1,techno,none,,positive,,DVS1;Rene Wise
c_oqho7r6,I just played a 9-hour set at Stereo Montreal and wanted to share my experience,cool story but where's techno?,"Played a good amount of techno, let me share tracklist! ",1,techno,include,,neutral,,
p_1x1ky2i,DVS1 was incredible but Austin should be ashamed,,"DVS1 was incredible but Austin should be ashamed Greet set. Great sound system at a great venue. But only a 2 hour set with no more than 300 people at midnight and down to maybe 50 at 1:30. 

I don't understand how you can walk out of that. And tons of people on their phones, even turning the flash on, when there was a clear no phones policy. Seriously you're scrolling Instagram during this? Austin continues to live up to its reputation. I felt embarrassed.",0,,,,,,DVS1
c_peud2th,DVS1 was incredible but Austin should be ashamed,[post] DVS1 was incredible but Austin should be ashamed,"It’s the reality of techno man.

The general crowds aren’t built  
For it

And I LOVEEE dvs1 but especially when he plays mental sets the Normies just cant hang

As long as you had fun that’s all that matters ",0,,,,,,DVS1
c_peufqbp,DVS1 was incredible but Austin should be ashamed,It’s the reality of techno man. The general crowds aren’t built For it And I LOVEEE dvs1 but especially when he plays mental sets the Normies just cant hang As long as you had fun that’s all that matters,"The reality of techno in the US, perhaps.

In Europe, DVS1 means a packed club, playing a closing set until 8 AM.

My mind genuinely cannot comprehend how a club could be empty right after DVS1 played.",0,,,,,,DVS1
c_peuf9s7,DVS1 was incredible but Austin should be ashamed,[post] DVS1 was incredible but Austin should be ashamed,We had D. Dan in Tallinn playing for 30 people.,0,,,,,,D.Dan
c_peugbz4,DVS1 was incredible but Austin should be ashamed,"The reality of techno in the US, perhaps. In Europe, DVS1 means a packed club, playing a closing set until 8 AM. My mind genuinely cannot comprehend how a club could be empty right after DVS1 played.","Yeah that’s exactly what I said mate.

Europe gets it

The us gets it on a much smaller scale

But its growing and I’m hopeful with the progress.

Step by step we will the dance floors.

Honestly what works best in America is concept over name. People don’t know the names of the good techno artists yet. So if you provide them with a good concept and place to dance/be free from phones. They’ll show up and enjoy.

I’ve been doing my part in helping to grow the scene here for a while and I’m proud of the growth we’ve seen over the years.

Dvs1 at wall of sound Detroit is literally PACKED every single year. ",0,,,,,,
c_peufc74,DVS1 was incredible but Austin should be ashamed,[post] DVS1 was incredible but Austin should be ashamed,Instagramification of techno has given us an audience with 0 attention span that can't get into a set of there aren't big drops every 3 min,1,techno,none,authenticity,negative,,
c_peukzyv,DVS1 was incredible but Austin should be ashamed,[post] DVS1 was incredible but Austin should be ashamed,"It's a tragedy that the birthplace of practically all dance music is so hostile to it's artists.

I've seen many interviews with guys like Kevin Saunderson, Mills, Damier etc who were playing to small obscure rooms in the US and suddenly being booked to come to the UK & across Europe. Being completely shocked that when they turned up they were treated like heroes playing to thousands who knew their records inside out. Was mind blowing for them.",1,,none,,mixed,europe;uk,Damier;Jeff Mills;Kevin Saunderson
c_peudpcw,DVS1 was incredible but Austin should be ashamed,[post] DVS1 was incredible but Austin should be ashamed,"Was that at Kingdom? Yeah, I don't think there is much of a techno culture in Texas. I once saw Joyhauser at The Concourse Project and there were maybe 200 people in the audience. It was an earlier timeslot, but damn. On their Instagram, I saw there had played to thousands in Europe the week before. Stijn and Joris were looking at each other and shrugging about it.",0,,,,,,
c_peuj2da,DVS1 was incredible but Austin should be ashamed,Yeah that’s exactly what I said mate. Europe gets it The us gets it on a much smaller scale But its growing and I’m hopeful with the progress. Step by step we will the dance floors. Honestly what works best in America is concept over name. People don’t know the names of the good techno artists yet. …,"You mean the progress that has happened for the last 40 years? 
The American average is so far from anything that techno is these days that unless something drastic happens you will be listening to john summit for an eternity. The fact that a big part of techno and house came from the US is baffling to be considered what's going on there now. ",1,house;techno,exclude,history,negative,us,john summit
c_peufzhz,DVS1 was incredible but Austin should be ashamed,We had D. Dan in Tallinn playing for 30 people.,lol honestly that sounds amazing. If I wanna see d. Dan in nyc I’m packed like a sardine in a club,0,,,,,,d.dan
c_peumi1v,DVS1 was incredible but Austin should be ashamed,Yeah this was incredible but when I left I felt a little sad and embarrassed. Especially sad that it was over.,"The problem is that the promotor probably lost money on this event. The artist still needs to get paid, even when the promotor hasn’t sold enough tickets. So this promotor is unlikely to do another event, and if nobody else steps in, your scene dies little by little. ",0,,,,,,
c_peuq6re,DVS1 was incredible but Austin should be ashamed,"The reality of techno in the US, perhaps. In Europe, DVS1 means a packed club, playing a closing set until 8 AM. My mind genuinely cannot comprehend how a club could be empty right after DVS1 played.",The reality of techno in Austin. Not the US. NYC DC MIA LA CHI etc all pack him out,0,,,,,,
c_pezcp41,DVS1 was incredible but Austin should be ashamed,[post] DVS1 was incredible but Austin should be ashamed,"Austin is a tech bro rufus dufus college frat market. This happens with every major dj that isn’t commercial mainstream blah blah. 

Austin is literally the worst scene for good music. I’ve been to shows that would be sold out in la or nyc and the rooms are dead. No dancing no soul just phones and chatter. It’s an epidemic of no rhythm having white people especially men who are cerebrally inclined about why this or that are monumental but 0 physical response to the music. They know it’s world renowned and all the quantitative info in regard this or that dj or act buy they lack the soul and rhythm to respond to it in an authentic and appropriate manner. 

TLDR anywhere where straight white males dominant the dance floor you will have this phenomenon occur. ",1,,none,,neutral,austin,
c_peujgjj,DVS1 was incredible but Austin should be ashamed,You mean the progress that has happened for the last 40 years? The American average is so far from anything that techno is these days that unless something drastic happens you will be listening to john summit for an eternity. The fact that a big part of techno and house came from the US is baffling …,"No I mean the progress literally since 2020.

Yeah there’s shit music all over the place masquerading as techno but many cities have established and growing scenes of good techno. 

Collectives working hard to provide awesome experiences and great techno to bring people together

New York, Miami, Atlanta, LA, Detroit. It’s a beautiful thing to see. ",1,techno,exclude,,mixed,atlanta;detroit;la;miami;new york,
c_peuh084,DVS1 was incredible but Austin should be ashamed,[post] DVS1 was incredible but Austin should be ashamed,"Man, I'm in London and I miss the days pre-covid when the room would only be left with 50 or so people that cared. It creates a special vibe and you have space to dance. You'd rather have 50 techno enthusiasts left than 500 people who are only still there because they're high, and who don't know how to behave.",0,,,,,,
c_peuhpew,DVS1 was incredible but Austin should be ashamed,[post] DVS1 was incredible but Austin should be ashamed,i relocated from nyc to tecas. I’ve grown to appreciate the smaller crowds and treat it as a private experience since it would be crowded sweaty and expensive at home,0,,,,,,
p_1ol6bfb,What’s next for the techno scene?,,"What’s next for the techno scene? As we are seeing a lot of backlash online lately to the “tiktok djs” and people are fed up with the hard techno scene, how do you think the scene will evolve? The young generation seem to be attending less and less events and clubs are struggling to get by. Ar we going back to smaller events and community based movements? Are we going to see more appreciation for proper techno again? 

Sorry about the scattered thoughts. Curious what you think about the situation?",1,hard techno;techno,contested,authenticity,negative,,
c_nmft5rs,What’s next for the techno scene?,[post] What’s next for the techno scene?,Really depends where you are geographically. But overall the scene is doing fine. The best parties have no phone policies so you weren’t gonna find those on tiktok anyway. Techno has been here for decades and it will be here for decades to come. We’re fine.,0,,,,,,
c_nmfrmw7,What’s next for the techno scene?,[post] What’s next for the techno scene?,The scene is alive and well stop looking at these mainstream shitshows as 'techno',1,techno,exclude,authenticity,negative,,
c_nmgoga6,What’s next for the techno scene?,Really depends where you are geographically. But overall the scene is doing fine. The best parties have no phone policies so you weren’t gonna find those on tiktok anyway. Techno has been here for decades and it will be here for decades to come. We’re fine.,Nice freakin answer. %100. I'm a Metal drummer. People have been saying Rock is dead. Rock will never die. Techno will never die. Music has soul. You can't kill it no matter how many tik toks are in the crowd.,0,,,,,,
c_nmfvwws,What’s next for the techno scene?,How would you explain that so many good techno artists are now struggling to get any gigs these days if the scene is doing so well?,Who? Everyone seems to be touring and getting tons of gigs right now,0,,,,,,
c_nmfsu6o,What’s next for the techno scene?,How would you explain that so many good techno artists are now struggling to get any gigs these days if the scene is doing so well?,I mean its underground music,1,,none,authenticity,neutral,,
c_nmftpf1,What’s next for the techno scene?,[post] What’s next for the techno scene?,"You're not looking hard enough, there's plenty of interesting stuff bubbling under at smaller events.",0,,,,,,
c_nmh60yp,What’s next for the techno scene?,Nice freakin answer. %100. I'm a Metal drummer. People have been saying Rock is dead. Rock will never die. Techno will never die. Music has soul. You can't kill it no matter how many tik toks are in the crowd.,Metal and Techno - my two passions.,0,,,,,,
c_nmfycuh,What’s next for the techno scene?,"Many those who were active before covid. For example Remco Beekwilder, Nur Jaber, Antigone, Under Black Helmet, Emmanuel just to name a few.",None of them were very popular before Covid.  Some people’s careers just fizzle out and that’s normal,0,,,,,,
c_nmfskk7,What’s next for the techno scene?,[post] What’s next for the techno scene?,"No phones, No influencers, DJ in the corner, vinyl mixing, No pre recorded sets to match some Ai garbage movie",0,,,,,,
c_nmft02w,What’s next for the techno scene?,[post] What’s next for the techno scene?,"Depends, amsterdam breathes techno events and very good ones",0,,,,,,
c_nmg2dsb,What’s next for the techno scene?,"They were all popular in the scene around 2016-2017, i don’t know why you’d say the contrary","Ok and most artists who had some pop in 2016 are gone by now. In all genres. You can look at any point in music history, then look forward 10 years and see most artists dropped off.",0,,,,,,
c_nmfrqx9,What’s next for the techno scene?,[post] What’s next for the techno scene?,Back to 2000’s techno trance for what I’ve seen,1,,none,history,neutral,,
c_nmfyboo,What’s next for the techno scene?,"Don’t get me wrong, I’m onboard with what you’re saying. However from my experience, most of the venues at my city are struggling to fill the club these days. So I wonder what do we need to do in order to get back to the good old pre covid times?",Organise an illegal abandoned warehouse party or bush doof on private land or something. Get back to the roots of the underground DIY aesthetics of electronic music.,0,,,,,,
c_nmi01wl,What’s next for the techno scene?,"Just come to Berlin, lol. The club experience here comes with plenty other nuisances though. I have no official data to prove it, but I’m pretty Berghain was the first big techno club to enforce the “no phones” policy, which here should be read as “no pictures ever or you get the boot”. There are a …","Berlin is up it's own ass with their clubs though.
Before the boom, you could get in most clubs fine (Berghain was always the outlier) but now I need my Matrix outfit to even get noticed by the bouncer.",0,,,,,,
c_nmg5bw0,What’s next for the techno scene?,"Many those who were active before covid. For example Remco Beekwilder, Nur Jaber, Antigone, Under Black Helmet, Emmanuel just to name a few.","It’s tough to stay relevant. Especially in this scene with the travel, hours and substances",0,,,,,,
p_1r40o07,Best sets that have you itching for the release of tension,,"Best sets that have you itching for the release of tension Hello Techno fans, I'm hoping you can provide me with some good driving sets that have you itching for that release of tension. I'm into modern 140ish techno but im sort of burnt out from some of the more relenting stuff. I'm looking for something where the dj is really playing with emotions and not just pounding the dance floor. Id still like a good bit of energy though. 

Thanks!",1,techno,none,tempo;mood,mixed,,
c_o58agas,Best sets that have you itching for the release of tension,[post] Best sets that have you itching for the release of tension,Any Speedy J Set. Especially 2012-2019 era.,0,,,,,,Speedy J
c_o58s5sb,Best sets that have you itching for the release of tension,[post] Best sets that have you itching for the release of tension,"[Dustin Zahn at Snax 2013](https://soundcloud.com/dustin-zahn/live-from-berghain-snax-party?si=c46137b35c07456bbb5dce532bd1aaac&utm_source=clipboard&utm_medium=text&utm_campaign=social_sharing)

I think this is in the Mount Rushmore of sets. The level of understanding of the environment, layering of music and tempo, energy that this set brings, sexiness, it's unparalleled. I listen to this set monthly.",1,,none,tempo;sound;mood,positive,,Dustin Zahn
c_o58apmq,Best sets that have you itching for the release of tension,[post] Best sets that have you itching for the release of tension,[https://soundcloud.com/resident-advisor/ra-994-d-dan](https://soundcloud.com/resident-advisor/ra-994-d-dan),0,,,,,,D. Dan;d.dan
c_o58eint,Best sets that have you itching for the release of tension,[post] Best sets that have you itching for the release of tension,"Listen to Phil Berg b2b Lobster | Vault Sessions, BRET | 09 APR 2022 by Phil Berg b2b Lobster on #SoundCloud
https://on.soundcloud.com/aP7IlT90P0U3qYUNKl


on a semi related note. i know its not techno but amapiano  the genre that gave me that felling by far the most. its super chill music but once youre hooked it wont let you go.
Kosta Titch big flexa got me into it",1,amapiano,exclude,,positive,,Kosta Titch;Lobster;Phil Berg
c_o5afps8,Best sets that have you itching for the release of tension,[post] Best sets that have you itching for the release of tension,"ANNĒ x SHDW. It's not to be missed, a great set [ https://on.soundcloud.com/Fph7yU1vXRMA2Jbwlg ](https://on.soundcloud.com/Fph7yU1vXRMA2Jbwlg)",1,,none,,positive,,ANNĒ;SHDW
c_o58f2hj,Best sets that have you itching for the release of tension,[post] Best sets that have you itching for the release of tension,"Richie Hawtin at Pyramid at Amnesia - Ibiza, Spain
https://youtu.be/dQEdweYmvDo


Oscar Mulero at Reaktor 2019
https://youtu.be/HOzFF47uYEg",0,,,,,,Oscar Mulero;Richie Hawtin
c_o59ok1w,Best sets that have you itching for the release of tension,[post] Best sets that have you itching for the release of tension,"Rene Wise closing at Openground:
https://on.soundcloud.com/MaqBBAhElylYi3irDQ
Best set I have ever heard even though he really starts to get into the flow starting from the 2th hour onwards. 
The last two hours are just soo deep and yet so groovy and driving at times, it was beautiful to experience it live :)",1,,none,rhythm;mood,positive,openground,Rene Wise;SHDW
c_o58fp9o,Best sets that have you itching for the release of tension,"Listen to Phil Berg b2b Lobster | Vault Sessions, BRET | 09 APR 2022 by Phil Berg b2b Lobster on #SoundCloud https://on.soundcloud.com/aP7IlT90P0U3qYUNKl on a semi related note. i know its not techno but amapiano the genre that gave me that felling by far the most. its super chill music but once you…","Big fan of both of them. Will definitely check it out. 

Thats interesting ive been looking for more chill music that can give me the same techno itch",1,techno,none,,positive,,
c_o58kw5n,Best sets that have you itching for the release of tension,[post] Best sets that have you itching for the release of tension,"DVS1 b2b Oscar Mulero 
https://on.soundcloud.com/G3oXrNTv2DnOYw5Vv7",0,,,,,,DVS1;Oscar Mulero
c_o593aet,Best sets that have you itching for the release of tension,[post] Best sets that have you itching for the release of tension,"I mean, it's more melodic techno 

But Mathame - UMF Europe 2023.

Absolutely Ferocious and Devastating.

And they still had Sonique - Sky (Mathame Remix) in their back pocket, and released that nuclear bomb 3/4's of the way in.",1,melodic techno,include,mood,positive,,But Mathame;Mathame;Sonique
c_o59lirk,Best sets that have you itching for the release of tension,[post] Best sets that have you itching for the release of tension,I’d say Luigi tozzi is something you might like.,0,,,,,,Luigi Tozzi
c_o5c1cfo,Best sets that have you itching for the release of tension,[post] Best sets that have you itching for the release of tension,"MONUMENT always uploads really great Techno sets that are mostly hypnotic, atmospheric, or are pushing techno into psychedelic territory. I always go through their mixes to balance out my taste for the current faster groovy stuff.

[MNMT - Marie Pravda](https://on.soundcloud.com/XoojKjYKn94W79wK7N)",1,techno,none,mood,positive,,Maria Pravda;Marie Pravda;MNMT
c_o5ethie,Best sets that have you itching for the release of tension,[post] Best sets that have you itching for the release of tension,"Colin Benders HATE Podcast (2024, I think).",0,,,,,,Colin Benders
c_o58gt22,Best sets that have you itching for the release of tension,Big fan of both of them. Will definitely check it out. Thats interesting ive been looking for more chill music that can give me the same techno itch,"it clicked with me when i heard it in a club, so if it doesnt work right away give it a different try.",0,,,,,,
c_o59sjsy,Best sets that have you itching for the release of tension,[post] Best sets that have you itching for the release of tension,"Dave C Sonar 2007 

https://youtu.be/sA1QZF0_w48?si=tYBxZ-NvqPHO_pND",0,,,,,,Dave Clarke
```

# Output format

Return one CSV (UTF-8, comma-separated, fields containing commas, quotes or line breaks in
double quotes) with exactly these columns, in this order, one row per input unit, in the
same order as the input:

`unit_id,genre_relevant,genre_labels,boundary,criteria,stance,places,artists,notes`

- Copy `unit_id` unchanged from the input. Do not add, skip or merge units.
- Allowed values: `genre_relevant` is `1` or `0`; `boundary` is `include`, `exclude`,
  `contested` or `none`; `stance` is `positive`, `negative`, `mixed` or `neutral`;
  `criteria` uses only the values in the table above.
- Multi-value columns (`genre_labels`, `criteria`, `places`, `artists`) are separated with
  `;` and no spaces, e.g. `tempo;sound`.
- If `genre_relevant = 0`, leave `genre_labels`, `boundary`, `criteria`, `stance` and
  `places` empty. Still fill `artists` whenever the unit names an artist.
- Artist names: no suggestion list is available here. Write names as in the text with
  their usual capitalisation, and map obvious aliases to the main name (`Hawtin` and
  `Plastikman` become `Richie Hawtin`). Do not include labels, clubs, festivals or Reddit
  users.
- `notes`: keep it short. Use it for sarcasm, uncertainty, a second `boundary` claim, or a
  problem with the guide. **When you are unsure between two values, pick the better one and
  explain the doubt in `notes`.** Never leave a unit out because it is hard.
- Output only the CSV, with a header row and no text before or after it.

# Units to code

The units follow in the next messages, one CSV per message. Answer each message with one
CSV for exactly the units in that message.
