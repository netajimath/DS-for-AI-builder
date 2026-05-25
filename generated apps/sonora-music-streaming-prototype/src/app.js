(() => {
  const pages = [
    { id: 'splash', name: 'Splash Screen', group: 'Onboarding' },
    { id: 'welcome', name: 'Welcome Screen', group: 'Onboarding' },
    { id: 'login', name: 'Login', group: 'Onboarding' },
    { id: 'signup', name: 'Sign Up', group: 'Onboarding' },
    { id: 'preferences', name: 'Music Preferences', group: 'Onboarding' },
    { id: 'home', name: 'Home', group: 'Discovery' },
    { id: 'search', name: 'Search', group: 'Discovery' },
    { id: 'search-results', name: 'Search Results', group: 'Discovery' },
    { id: 'playlist-detail', name: 'Playlist Detail', group: 'Playback' },
    { id: 'album-detail', name: 'Album Detail', group: 'Playback' },
    { id: 'artist-profile', name: 'Artist Profile', group: 'Playback' },
    { id: 'full-player', name: 'Full Music Player', group: 'Playback' },
    { id: 'lyrics', name: 'Lyrics', group: 'Playback' },
    { id: 'queue', name: 'Queue', group: 'Playback' },
    { id: 'library', name: 'Library', group: 'Library' },
    { id: 'liked-songs', name: 'Liked Songs', group: 'Library' },
    { id: 'downloads', name: 'Downloads', group: 'Library' },
    { id: 'create-playlist', name: 'Create Playlist', group: 'Library' },
    { id: 'premium', name: 'Premium Subscription', group: 'Account' },
    { id: 'profile', name: 'Profile', group: 'Account' },
    { id: 'settings', name: 'Settings', group: 'Account' },
    { id: 'notifications', name: 'Notifications', group: 'States' },
    { id: 'offline', name: 'Offline Mode', group: 'States' },
    { id: 'empty', name: 'Empty State', group: 'States' },
    { id: 'loading', name: 'Loading State', group: 'States' },
    { id: 'error', name: 'Error State', group: 'States' },
    { id: 'success', name: 'Success State', group: 'States' }
  ];

  const covers = [
    'linear-gradient(135deg,#0D3758,#111827 44%,#FFD60A)',
    'linear-gradient(135deg,#3B145F,#0C1020 52%,#FF6FAE)',
    'linear-gradient(135deg,#153E37,#0B0E10 55%,#5CE1E6)',
    'linear-gradient(135deg,#321414,#09090B 50%,#FF9E4A)',
    'linear-gradient(135deg,#231F47,#080B12 48%,#FFD60A)',
    'linear-gradient(135deg,#033B4A,#0A0B0E 54%,#78FFD6)',
    'linear-gradient(135deg,#2F293A,#0A0A0B 50%,#9B7CFF)',
    'linear-gradient(135deg,#46220F,#0A0A0B 52%,#FFD60A)'
  ];

  const songs = [
    ['Horizons', 'Oceans Apart', '3:42'],
    ['Drift', 'Oceans Apart', '3:18'],
    ['Tidebreaker', 'Oceans Apart', '3:56'],
    ['Echoes', 'Oceans Apart', '4:01'],
    ['Far From Shore', 'Oceans Apart', '3:47'],
    ['Afterglow', 'Luna Skye', '3:48'],
    ['Starlit', 'Nova Skies', '3:32'],
    ['Golden Hour', 'Luna Ridge', '3:48'],
    ['Electric Dreams', 'The Midnight Coast', '4:05'],
    ['Better Days', 'Arlo Parks', '3:21']
  ];

  const q = (sel) => document.querySelector(sel);
  const route = () => (location.hash || '#home').replace('#','');
  const pageName = (id) => pages.find(p => p.id === id)?.name || 'Home';
  const routeTo = (id) => { location.hash = id; };

  const status = () => `<div class="statusbar"><span>9:41</span><span class="status-icons">▴ ▰ <i></i></span></div>`;
  const iconBtn = (icon, to = '') => `<button class="icon-btn" ${to ? `data-route="${to}"` : ''} aria-label="${icon}">${icon}</button>`;
  const bottomNav = (active = 'home') => `
    <nav class="bottom-tabs" aria-label="Primary tabs">
      ${[['home','⌂','Home'], ['search','⌕','Search'], ['library','▣','Library'], ['premium','◉','Premium']].map(([id, icon, label]) => `
        <button class="nav-item ${active === id ? 'active' : ''}" data-route="${id}"><span>${icon}</span><span>${label}</span></button>`).join('')}
    </nav>`;
  const cover = (i = 0, cls = 'sm') => `<span class="cover ${cls}" style="--cover:${covers[i % covers.length]}"></span>`;
  const row = (song, i, opts = {}) => `
    <div class="row ${opts.active ? 'active' : ''}">
      ${cover(i, 'sm')}
      <div class="row-main"><strong>${song[0]}</strong><span>${song[1]}</span></div>
      <span class="row-meta">${song[2] || '•••'}</span>
      <button class="icon-btn" aria-label="More">⋯</button>
    </div>`;
  const miniPlayer = () => `
    <div class="mini-player">
      ${cover(1, 'sm')}
      <div class="row-main"><strong>Drift</strong><span>Oceans Apart</span></div>
      <button class="icon-btn yellow" data-route="full-player">▶</button>
    </div>`;
  const screenShell = (content, active = 'home', noTab = false) => `
    <main class="screen ${noTab ? 'no-tab' : ''}">
      ${status()}
      ${content}
      ${noTab ? '' : bottomNav(active)}
    </main>`;
  const sectionTitle = (title, to='') => `<div class="section-title"><h3>${title}</h3>${to ? `<a href="#${to}">See all</a>` : '<a href="#">See all</a>'}</div>`;
  const topbar = (title, back='home', right='') => `<div class="topbar">${iconBtn('←', back)}<div style="flex:1"><h2>${title}</h2></div>${right || iconBtn('⋯')}</div>`;

  function Splash() {
    return screenShell(`
      <div class="logo-splash">
        <div>
          <div class="soundmark" aria-label="Sonora logo"><span></span><span></span><span></span><span></span><span></span></div>
          <div class="splash-title">SONORA</div>
          <p class="muted" style="margin-top:12px">Music that moves you.</p>
          <div class="wave-line"></div>
          <button class="btn primary full" data-route="welcome" style="margin-top:42px">Enter Prototype</button>
        </div>
      </div>`, 'home', true);
  }
  function Welcome() {
    return screenShell(`
      <div class="welcome-art"></div>
      <h1 style="margin-top:22px">Discover. Listen.<br><span class="yellow">Anytime. Anywhere.</span></h1>
      <p class="muted" style="margin-top:12px; line-height:1.5">Millions of songs, curated playlists and mixes designed around your taste.</p>
      <div class="dots"><span class="active"></span><span></span><span></span></div>
      <button class="btn primary full" data-route="login">Get Started</button>
      <p class="muted" style="text-align:center;margin-top:16px">Already have an account? <a class="text-link" href="#login">Log in</a></p>`, 'home', true);
  }
  function Login() {
    return screenShell(`
      ${topbar('Welcome Back', 'welcome', '<span></span>')}
      <p class="muted" style="margin-bottom:22px">Log in to continue to Sonora.</p>
      <div class="field"><label>Email</label><input value="you@example.com" /></div>
      <div class="field"><label>Password</label><input type="password" value="password" /></div>
      <a class="text-link" style="display:block;text-align:right;margin-bottom:18px" href="#">Forgot Password?</a>
      <button class="btn primary full" data-route="home">Log In</button>
      <p class="muted" style="text-align:center;margin:20px 0 12px">or continue with</p>
      <div class="social-row"><div class="social">G</div><div class="social"></div><div class="social">♬</div></div>
      <p class="muted" style="text-align:center;margin-top:18px">Don’t have an account? <a class="text-link" href="#signup">Sign up</a></p>`, 'home', true);
  }
  function Signup() {
    return screenShell(`
      ${topbar('Create Account', 'login', '<span></span>')}
      <p class="muted" style="margin-bottom:20px">Join Sonora and start your journey.</p>
      <div class="field"><label>Full Name</label><input value="Jane Doe" /></div>
      <div class="field"><label>Email</label><input value="you@example.com" /></div>
      <div class="field"><label>Password</label><input type="password" value="password" /></div>
      <div class="field"><label>Confirm Password</label><input type="password" value="password" /></div>
      <p class="muted" style="font-size:12px;margin:4px 0 18px">☑ I agree to the <span class="yellow">Terms of Service</span> and <span class="yellow">Privacy Policy</span>.</p>
      <button class="btn primary full" data-route="preferences">Sign Up</button>
      <p class="muted" style="text-align:center;margin-top:18px">Already have an account? <a class="text-link" href="#login">Log in</a></p>`, 'home', true);
  }
  function Preferences() {
    const chip = (name, sel) => `<button class="chip ${sel ? 'selected' : ''}">${name}${sel ? ' ✓' : ''}</button>`;
    return screenShell(`
      ${topbar('Tell us your taste', 'signup', '<span></span>')}
      <p class="muted" style="margin-bottom:16px">Select favorite genres, moods and artists.</p>
      <h3 style="margin:18px 0 10px">Genres <span class="muted">(up to 5)</span></h3>
      <div class="chips">${['Pop*','Hip Hop','Rock*','Indie','EDM*','R&B','Jazz','Classical','Reggae','Latin*','K-Pop','Country'].map(x => chip(x.replace('*',''), x.includes('*'))).join('')}</div>
      <h3 style="margin:24px 0 10px">Moods <span class="muted">(up to 3)</span></h3>
      <div class="chips">${['Chill*','Happy','Energetic*','Romantic','Focus*','Sad','Party','Relax','Motivated'].map(x => chip(x.replace('*',''), x.includes('*'))).join('')}</div>
      <h3 style="margin:24px 0 10px">Favorite Artists</h3>
      <div class="grid-2">${['Luna Skye*','The Midnight','Arlo Parks','Glass Animals*'].map((x,i)=>`<button class="chip ${x.includes('*')?'selected':''}">${cover(i,'sm')}${x.replace('*','')}${x.includes('*')?' ✓':''}</button>`).join('')}</div>
      <button class="btn primary full" data-route="home" style="margin-top:26px">Save & Continue</button>`, 'home', true);
  }
  function Home() {
    return screenShell(`
      <div class="topbar"><div><p class="muted">Good evening,</p><h2>Alex</h2></div>${iconBtn('🔔','notifications')}</div>
      <section class="hero-album" data-route="album-detail">
        <p class="yellow" style="font-size:12px;font-weight:900">NEW ALBUM</p><h1>Horizons</h1><p>by Oceans Apart</p><button class="play-float" data-route="full-player">▶</button>
      </section>
      <div class="dots"><span class="active"></span><span></span><span></span><span></span></div>
      ${sectionTitle('Recently Played','library')}
      <div class="rail">${songs.slice(5,9).map((s,i)=>`<div class="tile" data-route="album-detail">${cover(i,'md')}<strong>${s[0]}</strong><span>${s[1]}</span></div>`).join('')}</div>
      ${sectionTitle('Trending Playlists','playlist-detail')}
      <div class="rail">${['Top 50','Chill Vibes','Workout','Night Drive'].map((n,i)=>`<div class="tile" data-route="playlist-detail">${cover(i+2,'md')}<strong>${n}</strong><span>${i===0?'Global hits':'Curated mix'}</span></div>`).join('')}</div>
      ${sectionTitle('Recommended Mixes For You','search-results')}
      <div class="grid-2">${['Ocean Mood','Late Drive'].map((n,i)=>`<div class="card flat">${cover(i+4,'md')}<h3 style="margin-top:10px">${n}</h3><p class="muted">Made for you</p></div>`).join('')}</div>`, 'home');
  }
  function Search() {
    return screenShell(`
      <h2>Search</h2>
      <div class="searchbar" style="margin-top:18px"><span>⌕</span><input value="" placeholder="Songs, artists, albums, playlists" /><span>🎙</span></div>
      ${sectionTitle('Browse by Genre','search-results')}
      <div class="grid-2">${['Pop 🎤','Hip Hop 🎧','EDM 💿','Rock 🎸','R&B 💜','Indie 🌿','Latin 🪕','Jazz 🎷'].map((g,i)=>`<button class="genre-tile" data-route="search-results"><span>${g}</span></button>`).join('')}</div>
      <h3 style="margin:24px 0 12px">Top Searches</h3><div class="chips">${['The Midnight','Luna Skye','Oceans Apart','Drift','Afterglow','Glass Animals','Chill Vibes','Bloom'].map(x=>`<button class="chip" data-route="search-results">${x}</button>`).join('')}</div>
      <h3 style="margin:24px 0 12px">Browse Categories</h3><div class="list">${['New Releases','Charts','Playlists','Podcasts & Shows','Live Events'].map(x=>`<div class="row"><div class="row-main"><strong>${x}</strong></div><span>›</span></div>`).join('')}</div>`, 'search');
  }
  function SearchResults() {
    return screenShell(`
      ${topbar('', 'search', '<span></span>').replace('<h2></h2>', '<div class="searchbar" style="height:40px"><span>⌕</span><input value="oceans apart"/><span>×</span></div>')}
      <div class="tabs"><button class="tab active">All</button><button class="tab">Songs</button><button class="tab">Artists</button><button class="tab">Albums</button><button class="tab">Playlists</button></div>
      <h3 style="margin:14px 0 10px">Top Result</h3>
      <div class="row active" data-route="artist-profile">${cover(2,'sm')}<div class="row-main"><strong>Oceans Apart</strong><span>Artist</span></div><span>›</span></div>
      ${sectionTitle('Songs','album-detail')}<div class="list">${songs.slice(0,4).map((s,i)=>row(s,i)).join('')}</div>
      ${sectionTitle('Albums','album-detail')}<div class="rail">${['Horizons','Waves of You','Behind the Tide'].map((n,i)=>`<div class="tile" data-route="album-detail">${cover(i,'md')}<strong>${n}</strong><span>Oceans Apart</span></div>`).join('')}</div>`, 'search');
  }
  function PlaylistDetail() {
    return screenShell(`
      ${topbar('Night Drive', 'library')}
      <div class="detail-hero">${cover(1,'lg')}<div><h1>Night Drive</h1><p class="muted">Late nights. Big feelings.</p><p class="muted">50 songs • 3h 18m</p></div></div>
      <div class="action-row"><button class="btn primary" data-route="full-player">▶ Play</button><button class="btn ghost">Shuffle</button><button class="icon-btn">⇩</button></div>
      <div class="row"><span style="font-size:24px">＋</span><div class="row-main"><strong>Add to Library</strong></div></div>
      <div class="list" style="margin-top:10px">${songs.slice(5,10).map((s,i)=>row(s,i+2, {active:i===0})).join('')}</div>${miniPlayer()}`, 'library');
  }
  function AlbumDetail() {
    return screenShell(`
      ${topbar('Album', 'home')}
      <div class="detail-hero">${cover(0,'lg')}<div><h1>Horizons</h1><p><span class="yellow">Oceans Apart</span></p><p class="muted">Album • 2023</p></div></div>
      <div class="action-row"><button class="icon-btn yellow" data-route="full-player">▶</button><button class="icon-btn">♡</button><button class="icon-btn">⇩</button><button class="icon-btn">⋯</button></div>
      <div class="list">${songs.slice(0,5).map((s,i)=>row(s,i)).join('')}</div>
      ${sectionTitle('More by Oceans Apart','artist-profile')}<div class="rail">${['Waves of You','Behind the Tide','Into the Blue'].map((n,i)=>`<div class="tile">${cover(i+3,'md')}<strong>${n}</strong><span>${2021-i}</span></div>`).join('')}</div>${miniPlayer()}`, 'library');
  }
  function ArtistProfile() {
    return screenShell(`
      <section class="hero-album" style="min-height:250px;background:linear-gradient(145deg,#142A36,#090A0C 55%,#FFD60A)">${iconBtn('←','search-results')}<div style="margin-top:auto"><h1>Oceans Apart ✓</h1><p>1.2M monthly listeners</p></div></section>
      <div class="action-row"><button class="btn primary">Follow</button><button class="icon-btn">⇧</button><button class="icon-btn">⋯</button></div>
      ${sectionTitle('Popular','album-detail')}<div class="list">${songs.slice(0,5).map((s,i)=>row([s[0], `${24-i*3}.1M plays`, '⋯'],i)).join('')}</div>
      ${sectionTitle('Albums','album-detail')}<div class="rail">${['Horizons','Bloom','Afterglow'].map((n,i)=>`<div class="tile">${cover(i,'md')}<strong>${n}</strong><span>Oceans Apart</span></div>`).join('')}</div>${miniPlayer()}`, 'library');
  }
  function FullPlayer() {
    return screenShell(`
      <div class="player-screen">
        <div class="topbar">${iconBtn('⌄','home')}<div style="text-align:center"><p class="muted" style="font-size:11px">PLAYING FROM ALBUM</p><strong>Horizons</strong></div>${iconBtn('⋯')}</div>
        <div class="cover xl player-art" style="--cover:${covers[0]}"></div>
        <div style="margin-top:22px;display:flex;justify-content:space-between;align-items:center"><div><h1>Drift</h1><p class="muted">Oceans Apart</p></div><button class="icon-btn">♡</button></div>
        <div style="margin-top:20px"><div class="progress knob" style="--value:42%"><span></span></div><div style="display:flex;justify-content:space-between;margin-top:8px;color:var(--muted);font-size:12px"><span>1:24</span><span>3:18</span></div></div>
        <div class="player-controls"><button class="icon-btn">↝</button><button class="icon-btn">⏮</button><button class="big-play">Ⅱ</button><button class="icon-btn">⏭</button><button class="icon-btn">↻</button></div>
        <div style="display:flex;justify-content:space-between;margin-top:auto"><button class="icon-btn">▣</button><button class="btn ghost small" data-route="lyrics">Lyrics</button><button class="icon-btn" data-route="queue">☰</button></div>
      </div>`, 'library', true);
  }
  function Lyrics() {
    return screenShell(`${topbar('Drift', 'full-player', iconBtn('⚑'))}<div class="lyrics"><p>We set our sails into the night</p><p>The waves were calm, the sky was clear</p><p class="current">Every heartbeat brings me closer<br>to you</p><p>Pulling me in like the ocean tide</p><p>Lost in your eyes, I can’t hide</p><p>Let the current take control</p><p>Wherever you go, I’ll go</p></div><div style="position:absolute;bottom:18px;left:18px;right:18px;display:flex;justify-content:space-between"><button class="icon-btn">⇧</button><button class="btn ghost small">Lyrics</button><button class="icon-btn">⤢</button></div>`, 'library', true);
  }
  function Queue() {
    return screenShell(`${topbar('Queue', 'full-player', '<button class="btn ghost small">Clear</button>')}<p class="muted" style="text-align:center;margin-top:-16px">15 tracks • 52m</p><h3 style="margin:24px 0 10px">Now Playing</h3>${row(['Drift','Oceans Apart','▮▮▮'],1,{active:true})}<h3 style="margin:22px 0 10px">Next In Queue</h3><div class="list">${songs.slice(2,8).map((s,i)=>row([s[0],s[1],s[2]],i+2)).join('')}</div>${miniPlayer()}`, 'library', true);
  }
  function Library() {
    return screenShell(`<div class="topbar"><h2>Library</h2><div style="display:flex;gap:8px">${iconBtn('⌕','search')}${iconBtn('+','create-playlist')}</div></div><div class="tabs"><button class="tab active">Playlists</button><button class="tab">Albums</button><button class="tab">Artists</button><button class="tab">Podcasts</button></div><div class="list">${[['Liked Songs','1,234 songs','liked-songs'],['Your Episodes','42 episodes','#'],['Recently Played','200 items','#'],['Downloads','128 items','downloads']].map(([a,b,to],i)=>`<div class="row" data-route="${to}">${cover(i+3,'sm')}<div class="row-main"><strong>${a}</strong><span>${b}</span></div><span>›</span></div>`).join('')}</div>${sectionTitle('Your Playlists','playlist-detail')}<div class="list">${['Sunset Drive','Chill Mornings','Workout Motivation','Focus Flow'].map((n,i)=>row([n, `${80-i*10} songs`, '⋯'],i)).join('')}</div>`, 'library');
  }
  function LikedSongs() {
    return screenShell(`${topbar('Liked Songs', 'library')}<div class="detail-hero" style="grid-template-columns:96px 1fr;align-items:center">${cover(6,'md')}<div><h1>Liked Songs</h1><p class="muted">1,234 songs</p></div></div><button class="btn primary full" style="margin:18px 0">Shuffle Play</button><div class="section-title"><span class="muted">Sort by Recently added ▾</span><span></span></div><div class="list">${songs.slice(6).concat(songs.slice(0,2)).map((s,i)=>row([s[0],s[1],'♥'],i+4)).join('')}</div>${miniPlayer()}`, 'library');
  }
  function Downloads() {
    return screenShell(`${topbar('Downloads', 'library', iconBtn('⚙','settings'))}<div class="tabs"><button class="tab active">All</button><button class="tab">Playlists</button><button class="tab">Albums</button><button class="tab">Episodes</button></div><div class="row active"><span style="font-size:26px;color:var(--success)">↓</span><div class="row-main"><strong>Offline Mix</strong><span>100 songs • 6h 24m</span></div><span>›</span></div>${sectionTitle('Downloaded Playlists','#')}<div class="list">${['Chill Vibes','Night Drive','Workout Hits','Deep Focus','The Daily Boost'].map((n,i)=>row([n, i===4?'Podcast • 24 episodes':'Playlist • '+(50-i*3)+' songs', '✓'],i)).join('')}</div><h3 style="margin:20px 0 10px">Downloading <a class="text-link" style="float:right">Pause all</a></h3>${row(['Night Drive','Playlist • 18 songs','Ⅱ'],1)}<div class="progress" style="--value:32%;margin:0 10px"><span></span></div>`, 'library');
  }
  function CreatePlaylist() {
    return screenShell(`<div class="topbar"><button class="btn ghost small" data-route="library">Cancel</button><span></span><button class="btn ghost small yellow">Create</button></div><div style="height:130px;border:1px dashed var(--border-strong);border-radius:20px;display:grid;place-items:center;color:var(--muted);margin:20px auto;width:140px">📷<br>Add Cover</div><div class="field"><label>Playlist Name</label><input value="Weekend Roadtrip" /></div><div class="row"><div class="row-main"><strong>Privacy</strong><span>Only you can see this playlist.</span></div><span>🔒 Private ›</span></div><h3 style="margin:22px 0 10px">Add Tracks</h3><div class="searchbar"><span>⌕</span><input placeholder="Search songs, artists, albums" /></div><div class="list" style="margin-top:12px">${songs.slice(0,6).map((s,i)=>`<div class="row">${cover(i,'sm')}<div class="row-main"><strong>${s[0]}</strong><span>${s[1]}</span></div><button class="icon-btn yellow">＋</button></div>`).join('')}</div>`, 'library', true);
  }
  function Premium() {
    return screenShell(`<h2>Choose Your Plan</h2><p class="muted" style="margin-top:6px">Enjoy ad-free music, offline listening and more.</p><div class="tabs"><button class="tab active">Monthly</button><button class="tab">Yearly Save 20%</button></div><div class="grid-2"><div class="card flat"><h3>Free</h3><h1>$0</h1><p class="muted">/month</p><p style="line-height:1.9;margin-top:12px">✓ Ad supported<br>✓ Shuffle only<br>✓ Limited skips<br>✓ Standard audio</p><button class="btn ghost full" style="margin-top:14px">Current Plan</button></div><div class="card" style="border-color:rgba(255,214,10,.42)"><h3 class="yellow">Premium</h3><h1>$9.99</h1><p class="muted">/month</p><p style="line-height:1.9;margin-top:12px">✓ Ad-free listening<br>✓ Play any song<br>✓ Unlimited skips<br>✓ Offline downloads<br>✓ High quality</p><button class="btn primary full" style="margin-top:14px">Upgrade</button></div></div><div class="grid-3" style="margin-top:16px"><div class="card flat">▦<br><small>Millions of songs</small></div><div class="card flat">≋<br><small>Every mood</small></div><div class="card flat">☁<br><small>Listen anywhere</small></div></div>`, 'premium');
  }
  function Profile() {
    return screenShell(`<div class="topbar"><div style="display:flex;gap:12px;align-items:center">${cover(5,'md')}<div><h2>Alex Morgan</h2><p class="muted">View profile</p><span class="chip selected" style="min-height:24px;font-size:11px">Premium</span></div></div>${iconBtn('⚙','settings')}</div><div class="grid-3"><div class="card flat"><span class="muted">Playlists</span><h3>37</h3></div><div class="card flat"><span class="muted">Followers</span><h3>428</h3></div><div class="card flat"><span class="muted">Following</span><h3>256</h3></div></div>${sectionTitle('Recently Played','library')}<div class="rail">${songs.slice(0,3).map((s,i)=>`<div class="tile">${cover(i,'md')}<strong>${s[0]}</strong><span>${s[1]}</span></div>`).join('')}</div>${sectionTitle('Public Playlists','playlist-detail')}<div class="list">${['Roadtrip Anthems','Late Night Vibes'].map((n,i)=>row([n, `${56-i*14} songs • by Alex Morgan`, '›'],i+2)).join('')}</div>`, 'premium');
  }
  function Settings() {
    const r = (a,b='›',on=false) => `<div class="setting-row"><div><strong>${a}</strong>${b!=='›'&&b!=='toggle'?`<p class="muted">${b}</p>`:''}</div>${b==='toggle'?`<span class="toggle ${on?'on':''}"></span>`:`<span class="muted">${b}</span>`}</div>`;
    return screenShell(`${topbar('Settings','profile','<span></span>')}<div class="card flat"><h3>Account</h3>${r('Account Settings')}${r('Manage Subscription')}${r('Restore Purchases')}</div><div class="card flat" style="margin-top:14px"><h3>Audio Quality</h3>${r('Streaming Quality','High')}${r('Download Quality','High')}${r('Download over Cellular','toggle',true)}</div><div class="card flat" style="margin-top:14px"><h3>Playback</h3>${r('Crossfade','Off')}${r('Gapless Playback','toggle',true)}${r('Autoplay','toggle',true)}</div><div class="card flat" style="margin-top:14px">${r('Notifications')}${r('Storage','12.4 GB Used')}${r('Privacy & Social')}${r('About Sonora','v3.2.1')}</div>`, 'premium');
  }
  function Notifications() {
    return screenShell(`${topbar('Notifications','home',iconBtn('⚙','settings'))}<h3>New</h3><div class="list" style="margin-top:10px">${[['New release: Horizons','by Oceans Apart is out now.','2m ago'],['Playlist update','Chill Vibes added 12 new songs.','15m ago'],['Luna Skye started following you','','2h ago'],['Your download is complete','Night Drive playlist is ready.','3h ago']].map((s,i)=>row([s[0],`${s[1]} ${s[2]}`,'●'],i)).join('')}</div><h3 style="margin:20px 0 10px">Earlier</h3><div class="list">${[['New episode','The Midnight Hour Podcast is live.','1d ago'],['Weekly recap','Your week in music is here.','2d ago']].map((s,i)=>row([s[0],`${s[1]} ${s[2]}`,'●'],i+6)).join('')}</div>`, 'home');
  }
  function Offline() {
    return screenShell(`${topbar('Offline Mode','home')}<div class="card" style="display:flex;gap:12px;align-items:center"><span style="font-size:30px;color:var(--accent)">☁</span><div><h3>You’re Offline</h3><p class="muted">No internet connection. Showing your downloads.</p></div></div><div class="tabs"><button class="tab active">Downloads</button><button class="tab">Playlists</button><button class="tab">Albums</button><button class="tab">Podcasts</button></div>${sectionTitle('Downloaded Playlists','#')}<div class="list">${['Chill Vibes','Night Drive','Workout Hits'].map((n,i)=>row([n, `${50-i*8} songs • ${(3.2-i*.5).toFixed(1)} GB`, '✓'],i)).join('')}</div>${sectionTitle('Downloaded Albums','#')}<div class="list">${['Horizons','Bloom','Afterglow'].map((n,i)=>row([n, 'Oceans Apart', '▶'],i+3)).join('')}</div>${miniPlayer()}`, 'home');
  }
  function EmptyState() { return statePage('⌕','No results found','We couldn’t find anything for “dreamy songs”.','Try something else','Browse all music','search'); }
  function LoadingState() {
    return screenShell(`<div class="searchbar"><span>⌕</span><input placeholder="Search for songs, artists, albums..."/><span>🎙</span></div><div class="chips" style="margin:18px 0">${Array.from({length:4}).map(()=>'<span class="skeleton skeleton-line" style="--w:70px;height:28px;border-radius:999px"></span>').join('')}</div><div class="grid-2">${Array.from({length:4}).map(()=>'<div><div class="skeleton skeleton-card"></div><div class="skeleton skeleton-line" style="--w:80%"></div><div class="skeleton skeleton-line" style="--w:52%"></div></div>').join('')}</div><div style="margin-top:24px">${Array.from({length:7}).map(()=>'<div class="skeleton skeleton-line" style="--w:100%;height:52px;border-radius:16px"></div>').join('')}</div>`, 'home');
  }
  function ErrorState() { return statePage('⌁','Something went wrong','We couldn’t load the content. Check your connection and try again.','Try Again','Go Offline','home', 'offline'); }
  function SuccessState() { return statePage('✓','Playlist created!','“Sunset Drive” is ready to take you anywhere.','View Playlist','Keep Browsing','playlist-detail', 'home'); }
  function statePage(icon, title, copy, primary, secondary, primaryRoute, secondaryRoute='home') {
    return screenShell(`<div class="state-center"><div class="illustration">${icon}</div><h1>${title}</h1><p class="muted" style="margin:12px 0 28px;line-height:1.5">${copy}</p><button class="btn primary full" data-route="${primaryRoute}">${primary}</button><button class="btn ghost full" style="margin-top:12px" data-route="${secondaryRoute}">${secondary}</button></div>`, primaryRoute === 'search' ? 'search' : 'home');
  }

  const renders = {
    splash: Splash,
    welcome: Welcome,
    login: Login,
    signup: Signup,
    preferences: Preferences,
    home: Home,
    search: Search,
    'search-results': SearchResults,
    'playlist-detail': PlaylistDetail,
    'album-detail': AlbumDetail,
    'artist-profile': ArtistProfile,
    'full-player': FullPlayer,
    lyrics: Lyrics,
    queue: Queue,
    library: Library,
    'liked-songs': LikedSongs,
    downloads: Downloads,
    'create-playlist': CreatePlaylist,
    premium: Premium,
    profile: Profile,
    settings: Settings,
    notifications: Notifications,
    offline: Offline,
    empty: EmptyState,
    loading: LoadingState,
    error: ErrorState,
    success: SuccessState
  };

  function navList(active) {
    const groups = [...new Set(pages.map(p => p.group))];
    return groups.map(group => `
      <div class="nav-section">${group}</div>
      ${pages.filter(p=>p.group===group).map((p,i)=>`<button class="page-link ${active===p.id?'active':''}" data-route="${p.id}"><span>${p.name}</span><small>${String(pages.indexOf(p)+1).padStart(2,'0')}</small></button>`).join('')}
    `).join('');
  }

  function render() {
    const id = renders[route()] ? route() : 'home';
    q('#app').innerHTML = `
      <div class="prototype-shell">
        <aside class="sidebar">
          <div class="brand-row"><div class="brand-mark">▶</div><div><strong>SONORA</strong><span>Music prototype</span></div></div>
          <p class="side-copy">Working mobile app prototype generated from the Master Engineering Package V2 music-streaming system. Primary: <b class="yellow">#FFD60A</b>. Font stack: Roboto.</p>
          <div class="page-list">${navList(id)}</div>
        </aside>
        <section class="workspace">
          <div class="phone-wrap"><div class="phone"><div class="phone-inner">${renders[id]()}</div></div></div>
          <aside class="meta-panel">
            <div class="meta-card">
              <p class="yellow" style="font-weight:900;letter-spacing:.14em;text-transform:uppercase;font-size:12px">Vibe Code Output</p>
              <h2>${pageName(id)}</h2>
              <p class="design-note">This is a real clickable prototype, not a static image. Use the left navigation or tap the app controls inside the phone to move across all requested screens.</p>
              <div class="meta-grid">
                <div class="meta-kpi"><span class="muted">Screens</span><strong>${pages.length}</strong></div>
                <div class="meta-kpi"><span class="muted">Primary</span><strong>#FFD60A</strong></div>
                <div class="meta-kpi"><span class="muted">Theme</span><strong>Dark</strong></div>
                <div class="meta-kpi"><span class="muted">Font</span><strong>Roboto</strong></div>
              </div>
              <p class="design-note">Yellow is applied to CTAs, active navigation, progress bars, selected chips, play controls and highlights through design tokens.</p>
              <div style="display:flex;gap:10px;margin-top:18px;flex-wrap:wrap"><button class="btn primary" data-route="splash">Start Flow</button><button class="btn ghost" data-route="loading">Check States</button></div>
            </div>
          </aside>
        </section>
      </div>`;
  }

  document.addEventListener('click', (e) => {
    const target = e.target.closest('[data-route]');
    if (target) {
      e.preventDefault();
      routeTo(target.dataset.route);
    }
  });
  window.addEventListener('hashchange', render);
  if (!location.hash) location.hash = 'splash';
  render();
})();
