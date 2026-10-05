## What you are building

This guide sets up a personal internet radio stream: you mix in Rekordbox on a Windows PC and anyone with your link hears it live. It is modelled on Figment's working Icecast server, adapted for Rekordbox.

<!--DIAGRAM-->

Audio moves left to right. Icecast is the only part listeners touch; the three programs before it exist to get Rekordbox's sound into it.

## What you need

You need one Windows 10 or 11 PC, four programs, and access to your router if people outside your home will listen. Icecast, BUTT and VB-CABLE are free (VB-CABLE is donationware); Rekordbox is a free download with paid plans.

| Program | Its job | Get it |
| --- | --- | --- |
| Rekordbox 7 | Plays and mixes the music | [rekordbox.com/en/download](https://rekordbox.com/en/download/) |
| VB-CABLE | Virtual audio cable that carries Rekordbox's master output to the encoder | [vb-audio.com/Cable](https://vb-audio.com/Cable/) |
| BUTT 1.47.0 | Encoder that turns that audio into MP3 and sends it to Icecast | [danielnoethen.de/butt](https://danielnoethen.de/butt/) |
| Icecast 2.5.0 | Server that listeners connect to | [icecast.org/download](https://icecast.org/download/) |

Rekordbox cannot send audio to Icecast by itself, which is why the cable and the encoder sit in between. A DJ controller is optional but makes monitoring easier (see the Rekordbox section).

## Install and configure Icecast

Icecast is installed once and then needs a few edits to one file, `icecast.xml`: your own passwords, the port and the listener limit.

1. Download the Windows installer from [icecast.org/download](https://icecast.org/download/) and run it. Note the install folder. On Figment's PC it is `C:\Program Files (x86)\Icecast` (version 2.4.4); the newer 64-bit installer may choose `C:\Program Files\Icecast`.
2. Open Notepad with right-click > **Run as administrator**, then open `icecast.xml` from the install folder. Without administrator rights Windows will not let you save into Program Files.
3. Change the settings in the table below and save the file.
4. Start the server by double-clicking `icecast.bat` in the install folder. A console window opens; leave it open (minimized is fine) for as long as you stream. If your version has no `icecast.bat`, open a Command Prompt in the install folder and run `bin\icecast.exe -c icecast.xml`.
5. Check it: open `http://localhost:8000` in a browser. You should see the Icecast status page. The admin pages are at `http://localhost:8000/admin/` and ask for the admin user and password you set.

| Setting in icecast.xml | Set it to | Why |
| --- | --- | --- |
| `<source-password>` | A password you invent | BUTT uses it to connect. The file ships with `hackme`; never keep it. |
| `<relay-password>` and `<admin-password>` | Two more passwords you invent | Same reason: the shipped defaults are public knowledge. |
| `<admin-user>` | Any name you like | Login name for the admin pages. |
| `<port>` inside `<listen-socket>` | `8000` | The default. If another program already uses 8000, pick a free one such as `8181` and use it everywhere this guide says 8000. |
| `<clients>` inside `<limits>` | `50` | Maximum simultaneous listeners. Figment's server uses 50; the shipped default is 100. |
| `<hostname>` | Your public IP address or domain name | Icecast uses it when it builds listen links. `localhost` is fine while testing. |
| `<location>` and `<admin>` | Your area and a contact email | Shown on the status page. |

Leave everything else alone, including the `<sources>` limit of 2. Do not add a `<bind-address>` of `127.0.0.1` to the listen socket you want friends to reach: that makes the port answer only on your own PC.

After any later edit to `icecast.xml`, close the console window and start `icecast.bat` again.

## Get Rekordbox audio into the stream

Rekordbox plays into the virtual cable, and BUTT picks the audio up at the cable's other end and sends it to Icecast.

### 1. Install VB-CABLE

1. Download the driver pack from [vb-audio.com/Cable](https://vb-audio.com/Cable/) and extract the whole zip.
2. Right-click the setup program (`VBCABLE_Setup_x64.exe`) and choose **Run as administrator**.
3. Restart the PC.

Windows now has two new devices: **CABLE Input** (a playback device) and **CABLE Output** (a recording device). Whatever plays into CABLE Input comes out of CABLE Output.

### 2. Point Rekordbox at the cable

Open **Preferences > Audio** in Rekordbox and follow the row that matches your setup.

| Your setup | What to set | How you hear yourself |
| --- | --- | --- |
| DJ controller connected | Pick the controller as the audio device. Tick **Output audio from the computer's built-in speakers and your DJ equipment (PC MASTER OUT)**. In the output device list choose the entry that pairs your controller with CABLE Input. | Through the controller's speaker and headphone outputs, as usual. |
| Laptop only, no controller | Pick **CABLE Input (VB-Audio Virtual Cable)** as the audio device. | In Windows Sound settings open **Recording > CABLE Output > Properties > Listen**, tick **Listen to this device**, and choose your speakers or headphones. |

AlphaTheta documents the PC MASTER OUT method for the DDJ-FLX4 and says streaming is not guaranteed on every system, so test before a real set ([Rekordbox FAQ](https://rekordbox.com/en/support/faq/operation-hints-6), [Crossfader walkthrough](https://wearecrossfader.co.uk/blog/stream-from-rekordbox-with-no-soundcard/)).

### 3. Set up BUTT

Install BUTT, open **Settings**, and under **Main > Server** click **ADD**. Fill in the server like this, then save.

| BUTT field | Value |
| --- | --- |
| Name | Anything, for example `My Icecast` |
| Type | Icecast |
| Address | `127.0.0.1` (BUTT and Icecast run on the same PC) |
| Port | `8000` |
| Password | Your `<source-password>` |
| Icecast mountpoint | `listen.mp3` |
| Icecast user | `source` |

Then open the **Audio** tab:

- **Audio device:** CABLE Output (VB-Audio Virtual Cable), with left and right mapped to channels 1 and 2.
- **Codec:** MP3. It plays in browsers, VLC and apps that only accept MP3 stream links, such as Second Life.
- **Bitrate:** 192 kbps is a good start; drop to 128 kbps if your upload is slow.

## Go live and share the listener link

Start the three programs in this order every time, test the stream on your own PC, then hand out the link.

1. Start Icecast with `icecast.bat` and leave its window open.
2. Open Rekordbox and play a track.
3. In BUTT, check that the level meter moves, then click the **play** button. BUTT shows that it is connected and starts counting stream time.
4. Test on the same PC: open `http://localhost:8000/listen.mp3` in a browser or in VLC (**Media > Open Network Stream**). Expect a delay of several seconds behind Rekordbox; that is normal for Icecast.
5. To stop, click BUTT's stop button, then close the Icecast window.

Which link you share depends on where the listener is.

| Listener is | Link to share | Extra setup |
| --- | --- | --- |
| On your PC | `http://localhost:8000/listen.mp3` | None |
| On your home network | `http://YOUR-LOCAL-IP:8000/listen.mp3` | Allow Icecast through Windows Firewall when Windows asks. Find the local IP with `ipconfig` in a Command Prompt. |
| Anywhere on the internet | `http://YOUR-PUBLIC-IP:8000/listen.mp3` | In your router, forward TCP port 8000 to your PC's local IP. Find the public IP by searching "what is my IP". |

Test the internet link from a phone on mobile data, not on your own Wi-Fi. A home public IP can change, so re-check it before each set or use a free dynamic DNS name.

Budget your upload speed: each listener uses the stream bitrate, so 50 listeners at 192 kbps need about 9.6 Mbps of upload.

## Plan the first set

Figment plans a two-hour set as 30 to 40 tracks in four blocks, written out as a plain text set list with key and BPM beside each track.

| Block | Minutes | What goes here |
| --- | --- | --- |
| Warm-up | 0 to 20 | Smoother or slower tracks that ease listeners in |
| Main section | 20 to 90 | Energy rises gradually: more upbeat tracks, bigger drops, recognizable hits |
| Peak | 90 to 110 | The highest-energy tracks of the night |
| Cool-down | 110 to 120 | Softer tracks that bring the mood back down |

- Collect a few more tracks than you need so you have options on the night.
- Order neighbours by compatible key and similar BPM, raising BPM gradually.
- During a transition, cut the bass on the outgoing track as the next bassline comes in.
- Run every transition once before going live and note the tricky ones.

Figment's saved playlists are VirtualDJ files (`.vdjfolder` and VirtualDJ-style `.m3u`) that point at folders on Figment's drives or at SoundCloud track IDs, so they will not load on another PC. Ask for the text set lists instead and build the playlist in Rekordbox from your own copies. Figment's tracks are mostly `.ogg`; confirm Rekordbox loads that format before relying on it, and convert to MP3 or FLAC if it does not.

## Troubleshooting

Most problems are a wrong port, a wrong password or audio going to the wrong device. Icecast writes its errors to `log\error.log` in the install folder.

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Windows will not save `icecast.xml` | Notepad is not running as administrator | Reopen Notepad with **Run as administrator** and save again |
| BUTT will not connect | Icecast is not running, or the port or source password differs from `icecast.xml` | Start `icecast.bat`, then compare BUTT's port and password with the file |
| BUTT connects but the meter is flat | Rekordbox is not playing into CABLE Input, or BUTT is not listening to CABLE Output | Recheck Rekordbox **Preferences > Audio** and BUTT's **Audio** tab |
| You cannot hear your own mix | Audio goes only to the cable | Turn on PC MASTER OUT with a controller, or **Listen to this device** without one |
| It plays on `localhost` but friends cannot connect | Port not forwarded, firewall blocking, or a `<bind-address>` of `127.0.0.1` on that port | Forward the port, allow Icecast in Windows Firewall, remove the bind address, restart Icecast |
| The link worked last week and not today | Your public IP changed | Look it up again or set up dynamic DNS |
| Listeners hear dropouts | Listeners times bitrate exceeds your upload speed | Lower BUTT's bitrate to 128 kbps or lower `<clients>` |
| Edits to `icecast.xml` seem ignored | Icecast reads the file only at start | Close the console window and run `icecast.bat` again |

## Sources

- [Icecast download page](https://icecast.org/download/)
- [Icecast basic setup](https://icecast.org/docs/icecast-trunk/basic_setup/)
- [Icecast config file reference](https://icecast.org/docs/icecast-trunk/config_file/)
- [Icecast on Windows](https://icecast.org/docs/icecast-trunk/win32/)
- [BUTT home page](https://danielnoethen.de/butt/) and [BUTT manual](https://danielnoethen.de/butt/manual.html)
- [VB-CABLE](https://vb-audio.com/Cable/)
- [Rekordbox download](https://rekordbox.com/en/download/) and [Rekordbox FAQ](https://rekordbox.com/en/support/faq/operation-hints-6)
- [Crossfader: stream from Rekordbox with no soundcard](https://wearecrossfader.co.uk/blog/stream-from-rekordbox-with-no-soundcard/)
- Figment's own files: the Icecast 2.4.4 install folder and the set lists in the Music stuff folder
