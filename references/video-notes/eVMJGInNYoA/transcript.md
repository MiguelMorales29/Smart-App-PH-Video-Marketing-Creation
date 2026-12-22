# Transcript — How to Make Premium Vox-Style Documentary Animations With Claude AI

- **Video ID:** `eVMJGInNYoA`
- **URL:** https://www.youtube.com/watch?v=eVMJGInNYoA
- **Uploader:** RandomAI
- **Duration:** 13:48 (828.5s)
- **Source:** YouTube English auto-captions (deduplicated)
- **Raw segments:** 791 -> **Deduplicated lines:** 394

---

[00:01] A couple of months ago, I made a video showing that Claude can make Vox style
[00:03] motion graphics, and the video literally
[00:05] pulled in over 100,000 views. But
[00:08] honestly, compared to what Claude can
[00:10] make now, those animations look pretty
[00:12] basic. Let me show you exactly what I
[00:14] mean, side by side. On the left is what
[00:16] Claude made back then, and on the right
[00:19] is what it makes today. Just look at how
[00:21] much better it's gotten. The paper
[00:23] textures, the cutout shadows, the camera
[00:25] moving through every scene, and the
[00:27] sound design. It actually looks like
[00:29] something straight out of a real high
[00:31] quality Vox style documentary video. And
[00:33] to really show you what it can do now,
[00:35] here's a full video that Claude made in
[00:37] this style.
[00:38] >> The sinking of the Titanic became one of
[00:40] the greatest tragedies of the 20th
[00:43] century. On the night of April 14th,
[00:46] 1912, the world's largest ship struck an
[00:49] iceberg, claiming the lives of 1,500
[00:52] people.
[00:53] Thousands of articles have been written
[00:55] about this tragedy and countless
[00:57] investigations have been conducted, but
[01:00] it remains a mystery to this day why the
[01:03] ship's captain ignored the potential
[01:05] danger despite numerous warnings about
[01:07] icebergs.
[01:10] >> As you can see, that video looks really
[01:12] impressive. And the best part is that it
[01:14] doesn't look like all the other Claude
[01:16] animations out there. I've spent dozens
[01:18] of hours working with Claude and
[01:19] actually taught it how to creatively
[01:21] direct documentary animation properly.
[01:23] So this video is built from real 2.5D
[01:26] layers. Every cutout image is stacked at
[01:28] a different depth and a virtual camera
[01:30] moves smoothly through that world, which
[01:32] gives it that proper high quality
[01:34] documentary feel. And there's none of
[01:36] that robotic, stiff motion you usually
[01:38] get in the motion graphics and
[01:39] animations Claude makes. The creative
[01:41] direction here is really amazing, and
[01:44] the sound design is even better. And
[01:46] after all that work, I can now give
[01:48] Claude just one prompt and it makes
[01:49] videos like this on almost complete
[01:51] autopilot. So today, I'm going to show
[01:53] you exactly how to make these premium
[01:56] Vox style documentary animations with
[01:58] Claude step by step so you can start
[02:00] making them for your own channel or
[02:02] business. Let's get into it. All right,
[02:04] today I'm going to show you two
[02:05] different methods for making amazing Vox
[02:08] style documentary animations using
[02:10] Claude. We will cover a free method and
[02:12] a paid method. With the free method,
[02:14] you'll be building this entire system
[02:16] yourself. To do that, you just need to
[02:18] follow this video step by step. I'll
[02:20] teach you everything you need to know to
[02:22] train Claude to make these high quality
[02:24] documentary style animations. You're not
[02:26] just going to learn how to make the
[02:28] animations themselves, you will also
[02:30] learn exactly how to properly train
[02:32] Claude in this specific style,
[02:34] essentially turning it into your very
[02:36] own creative director. However,
[02:38] following this process does take a bit
[02:40] of time. You'll need to iterate with the
[02:41] model for a few hours to dial in that
[02:44] proper creative direction. So, if you're
[02:46] a complete beginner and don't know
[02:47] exactly what to look for, it might be a
[02:49] little challenging at first. Now, if you
[02:52] don't want to go through the hassle of
[02:53] training the model yourself, you can
[02:55] take the paid route. This second method
[02:57] gives you access to a pre-built kit
[02:59] which includes the complete fine-tuned
[03:01] system directly from my school
[03:03] community, the link of which is in the
[03:05] description and the pinned comment. All
[03:07] you need to do is head over to the
[03:08] classroom section, click on the course
[03:10] called Vox style documentaries with
[03:12] Claude and download the kit. Once you
[03:14] have that file, just hand it over to
[03:16] Claude. The file gives Claude all the
[03:18] information, tools, prompts, creative
[03:21] direction, and motion guidelines it
[03:22] needs to make these high quality
[03:24] animations. The model will set up
[03:26] everything completely on its own without
[03:28] you having to do any of the hard work.
[03:30] So that is the easy method. But anyway,
[03:33] let's get back to the core of this
[03:34] video. Let me show you exactly how you
[03:37] can train Claude to create these videos
[03:39] all by yourself. The first thing you
[03:40] need to understand is that these types
[03:42] of documentary animations consist of
[03:44] three main pillars. Pillar number one is
[03:47] the visual style. This includes the
[03:49] images, the paper cutouts, the camera
[03:51] movements, how the text animates, and
[03:53] everything visually on screen.
[03:55] Basically, the animation itself. Pillar
[03:57] number two is the creative direction.
[03:59] This is where most beginners fail when
[04:01] making videos with
[04:02] They only focus on the animations, but
[04:05] the animations only make sense and
[04:07] actually look beautiful when the model
[04:09] has proper creative direction. That's
[04:11] what ensures every single shot is
[04:13] creatively planned out and engaging to
[04:15] watch. Finally, pillar number three is
[04:17] the sound design. This covers the way
[04:19] our character speaks as well as the
[04:21] sound effects. Sound effects are the
[04:23] seasoning of the video. They truly make
[04:25] the animation feel complete and
[04:27] professional. So, it's audio plus sound
[04:30] effects. We're going to break down each
[04:32] of these parts one by one. All right,
[04:34] let's start with the visuals. The main
[04:36] hurdle here is that if you're a beginner
[04:38] without a background in motion design,
[04:40] you probably don't know the core
[04:41] principles, like how to properly ease an
[04:44] animation to turn a concept into a
[04:46] beautiful visual. Because of that, it is
[04:48] incredibly hard to describe how the
[04:50] animation should look using just text.
[04:52] The chances of you giving Claude a
[04:54] simple text prompt and having it
[04:56] one-shot a breathtaking animation are
[04:58] pretty much zero. Most of us don't have
[05:00] years of motion design experience,
[05:02] right? So, we can't easily explain these
[05:05] complex animations to Claude. The only
[05:07] solution is to show the model what good
[05:09] motion graphics look like. We need to
[05:11] provide actual reference videos so
[05:13] Claude can properly analyze them and
[05:15] extract all the necessary information.
[05:17] The best place to find reference videos
[05:19] for any type of motion graphics you want
[05:21] to make with Claude is Pinterest. It's
[05:23] the ultimate hub where creatives
[05:25] showcase their work. We can use these
[05:27] videos as visual references. This allows
[05:29] the model to analyze them, observe the
[05:31] motion and pacing, and essentially train
[05:33] itself to recreate the style. It
[05:35] extracts the generalized principles it
[05:37] needs, like how the virtual camera
[05:39] moves, the easing of the motion, and so
[05:41] on. To get started, simply head over to
[05:43] Pinterest and search for the topic you
[05:45] want to reference. Here, I just searched
[05:47] for documentary style animations, and
[05:50] you'll immediately see a ton of great
[05:52] examples. Most of these are already in
[05:54] that classic Vox style, so I didn't even
[05:56] need to type Vox. The first result here
[05:59] is fantastic. We can just take this
[06:01] specific video and feed it to the model
[06:03] as a reference to learn If you scroll
[06:05] through, you'll spot multiple videos
[06:07] with incredible quality. Take a look at
[06:09] this one I found. It's just a quick
[06:10] 3-second clip, but it looks incredibly
[06:13] polished and has excellent motion
[06:15] design. A short video like this is more
[06:17] than enough for the model to analyze.
[06:19] Claude will break it down and record
[06:21] exactly how proper animation and motion
[06:23] design rules translate into a real world
[06:25] project. You see, the model already
[06:27] understands the theory of good
[06:29] animation, things like ease in, ease
[06:31] out, and paper cutout styles. What it
[06:34] lacks is a concrete visual reference of
[06:36] how to turn those theories into reality.
[06:38] Providing these references bridges that
[06:40] gap perfectly and makes the job so much
[06:43] easier. So, just start collecting the
[06:45] videos that catch your eye and save them
[06:47] to use as references for the model. Once
[06:49] you've collected enough reference videos
[06:50] with the creative direction and motion
[06:52] you like, it's time to start the
[06:54] training process. Here is exactly what
[06:56] you do. After gathering your references
[06:58] from Pinterest, provide those video
[07:00] files to Claude along with this specific
[07:02] prompt. Feel free to copy the exact
[07:04] prompt I'm giving you right here. This
[07:06] prompt forces Claude to properly analyze
[07:08] the videos and extract all the crucial
[07:10] data it needs. In the prompt, I say, I
[07:13] want to make premium vox style
[07:15] documentary animations. I'm providing a
[07:17] few references. Go through them one by
[07:19] one, analyze each of them, and distill
[07:22] their generalized principles, the motion
[07:24] graphics, the animation principles, and
[07:26] how things move. Also, take into account
[07:28] the scripting direction and their
[07:30] overall approach. For the visuals, I
[07:32] want 2.5D images, and I want you to use
[07:35] image cutouts in our videos. I'll tell
[07:37] you later how we're going to get those
[07:38] image cutouts. For now, just analyze
[07:41] these videos and distill their formulas.
[07:43] Keep these animation rules in mind since
[07:45] they're required for high quality vox
[07:47] style documentary animations. Then, I
[07:50] list three unbreakable animation rules
[07:52] that Claude must follow. Rule number
[07:54] one, every motion needs to ease in and
[07:56] ease out properly. Rule number two, the
[07:58] virtual camera must follow motion design
[08:01] principles with proper ease in and ease
[08:03] out on every single camera move. I
[08:05] explicitly repeat the easing rule for
[08:07] the because the model will sometimes
[08:09] only ease the moving images and forget
[08:11] the camera, which completely ruins that
[08:13] professional look. And rule number
[08:15] three, use smooth transitions between
[08:17] scenes so we avoid that robotic
[08:19] slideshow motion the model defaults to.
[08:21] Once you send that, the model will start
[08:23] analyzing the videos and learning from
[08:25] them. Now, while the model is analyzing,
[08:27] let me quickly cover the settings I'm
[08:29] using. Right now, I'm running Opus 5.5
[08:31] on the extra effort level. Since we're
[08:33] feeding it a lot of reference images and
[08:35] videos, it takes a while to analyze them
[08:37] fully, so that extra effort setting is
[08:39] perfect here. You really don't need to
[08:41] use Fable 5.2 for this. It's just way
[08:44] too expensive compared to the minor bump
[08:46] in quality you get. The improvement with
[08:48] Fable 5.2 is maybe 5 to 6%, so it
[08:51] honestly doesn't make sense to use it
[08:53] here. Anyway, regarding those image
[08:55] cutouts, you've probably noticed that
[08:57] the elements in all these motion
[08:58] graphics are essentially cut out images.
[09:01] If we want true vox style animations, we
[09:04] have to give the model a way to generate
[09:05] these images on autopilot. To do that,
[09:08] we need an image MCP, a model context
[09:10] protocol that lets Claude generate
[09:12] images seamlessly. There are plenty of
[09:14] great MCPs out there for this. You could
[09:16] use the Higgsfield MCP, the 11 Labs MCP,
[09:20] the Fish Audio MCP, or even the Magnific
[09:23] or Top View MCP. All of these allow
[09:25] Claude to generate images using an
[09:27] integrated image model like Nano Banana
[09:29] 3 or GPT Image 2.6. By connecting one of
[09:32] these MCPs, the model can automatically
[09:35] create the images it needs and instantly
[09:37] drop them into your video. Of course, if
[09:39] you prefer to add the images manually,
[09:41] you can just find them on the internet,
[09:43] download them yourself, and then feed
[09:44] them directly to the model. Claude can
[09:46] also browse the web for public domain
[09:48] images and download them automatically.
[09:51] But if you want this entire video
[09:52] creation process to run on autopilot,
[09:55] connecting an image generation MCP is
[09:57] definitely the way to go. Keep that in
[09:59] mind. And that basically covers the
[10:01] visuals. Now, what about script writing?
[10:03] Honestly, current models are so
[10:05] incredibly smart that you don't even
[10:07] need to teach them how to write a good
[10:09] script anymore. A lot of people assume
[10:11] AI still writes generic, boring scripts,
[10:14] but that's simply isn't true. All you
[10:16] have to do is ask the model to do a deep
[10:18] dive research session on how to write
[10:20] professional documentary style scripts.
[10:22] The model will literally research it and
[10:24] write out a comprehensive instruction
[10:26] document for itself, detailing exactly
[10:28] how to craft a compelling documentary
[10:30] narrative. It's basically just a one
[10:32] prompt job now. As you can see on
[10:34] screen, the model has been training
[10:36] itself on our references. Now, I have to
[10:38] warn you, the very first result the
[10:40] model spits out will likely be somewhat
[10:42] mediocre. It might forget a few
[10:44] constraints. The first demo video it
[10:46] generates will be okay, but definitely
[10:49] not the best. This is where you step in
[10:51] as the creative director. You need to
[10:53] chat with the model and iterate. Watch
[10:55] the generated video yourself, spot the
[10:57] issues, and tell Claude, hey, these are
[10:59] the problems I'm seeing in this specific
[11:01] shot. Fix them. You just keep iterating.
[11:04] Honestly, I haven't found a shortcut for
[11:06] this part of the process. Even when I
[11:08] was developing my own custom Vox style,
[11:10] I had to spend about 3 to 4 hours going
[11:13] back and forth with the model to perfect
[11:14] it. But the magic is, once you finally
[11:17] get that perfect result, the model
[11:19] calibrates its settings. It locks in
[11:21] that exact level of quality so you can
[11:23] maintain it across all your future
[11:25] videos. Right now, the model just
[11:27] finished its analysis. From here, you'd
[11:29] ask it to create a demo video, iterate
[11:32] until it's flawless, and then save that
[11:34] specific style as your default for all
[11:36] future documentary animations. I've
[11:38] already gone through this grueling
[11:40] process once, so I'm not going to do it
[11:42] again live. But after doing all of that,
[11:44] you end up with a result that looks like
[11:46] this. Let me pull up one of my previous
[11:48] chats to show you just how easy it is to
[11:50] make a video on autopilot once the
[11:52] system is dialed in. In this earlier
[11:54] prompt, I simply asked the model for a
[11:56] few video ideas. It gave me a list, and
[11:58] I really loved this specific topic about
[12:00] the Hindenburg disaster. I asked the
[12:02] model to write a short 30 second script
[12:05] just for a demo, though you could easily
[12:07] ask it to write a 10 or 20 minute
[12:08] script. Once I approved the script, the
[12:10] system took over. It automatically
[12:12] generated the voiceover using my
[12:14] connected VoiceMCP. Then, it generated
[12:17] all the image cutouts. And after
[12:18] processing everything, it was able to
[12:20] one-shot this entire video about the
[12:23] Hindenburg. Check this out.
[12:24] >> The Hindenburg was the largest aircraft
[12:27] ever to fly, and it ended the age of the
[12:30] airship in half a minute. On the evening
[12:33] of May 6th, 1937,
[12:36] as it came in to land at Lakehurst, New
[12:38] Jersey, a flame appeared near its tail,
[12:41] and the hydrogen inside it burned,
[12:43] killing 36 people.
[12:46] Two governments investigated the
[12:48] disaster, but no one has ever proven
[12:51] what lit the spark.
[12:58] >> Now, as you can see, that video was completely one-shotted. I didn't ask the
[13:00] model to make a single change or tweak.
[13:02] Honestly, it could have been even better
[13:04] if I had given it a few specific
[13:06] directorial cues, but I didn't even
[13:08] bother. I just let it one-shot the whole
[13:10] thing. The true capabilities of these
[13:12] models are rising exponentially right
[13:14] now, and the future of video creation is
[13:16] going to be unbelievable. It is a wildly
[13:19] interesting time to be alive. Anyway,
[13:21] that is the complete step-by-step method
[13:24] for generating these videos yourself.
[13:26] But again, if you want to skip the hours
[13:27] of iteration and just want the pre-built
[13:30] system that works right out of the box,
[13:31] you can go to my school community. Just
[13:33] head to the classroom section, find the
[13:35] Vox style documentaries with Claude kit,
[13:37] and download the pre-built system for
[13:39] yourself so you don't have to do the
[13:41] heavy lifting. That's going to wrap it
[13:42] up for today's video. If you found this
[13:44] tutorial helpful, please don't forget to
[13:46] drop a like and subscribe for more
[13:47] content.
