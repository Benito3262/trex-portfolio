X="https://x.com/Trextxxy/status/"
reel=[
("videos","GMGN #GGC: gabbens calls a pump live","2112944849209188587","6,672 impressions",1),
("videos","GMGN #GGC: dev sold mid-stream","2113661778097762599","5,678 impressions",1),
("videos","GMGN #GGC: the random wallet that saved him","2114385119217885411","4,237 impressions",1),
("videos","GMGN #GGC: the sandwich","2114752831739642058","3,140 impressions",1),
("videos","grvt: app, docs and GitHub in one video","2114114721041318217","1.7K views",1),
("videos","Quip: same physics, no luck excuse","2113903322381897931","1.9K views",1),
("threads","How to use Grok to find the exact Web3 gig","2106987759005052941","23.6K views",0),
("threads","How to create motion graphics using only Grok","2113510732142952921","10.5K views",0),
("threads","How to position yourself for jobs & gigs","2114597895337058699","9.4K views",0),
("threads","How to grow on CT 101","2114235508243202480","7.3K views",0),
("threads","Connection 101","2115323612861272427","4.9K views",0),
("threads","Your KOL reach is limited, how to fix it","2107350138914271497","2.7K views",0),
("campaigns","VOICE: Thinking out Loud is Official","2124161611027902944","13,601 impressions",0),
("campaigns","VOICE: put your opinions to work","2126724709467468284","2,133 impressions",0),
("campaigns","Quip World (X Article)","2092146158273503684","5.4K views",0),
("campaigns","Xora Finance: the payday mistake (X Article)","2079482413256704005","8.2K views",0),
("campaigns","AgentOS: I have been rude","2096267736296915286","5.1K views",0),
]

def card(i,c,t,id,v,vid):
  th=f'<div class="still"><img loading="lazy" src="v/{id}.jpg" alt=""><span class="playdot">▶</span></div>' if vid else f'<div class="still txt"><span>{c[:-1]}</span></div>'
  return f'<button class="fcard" data-cat="{c}" data-id="{id}" data-vid="{vid}" data-title="{t}" data-v="{v}"><span class="num">{i:02d}</span>{th}<div class="fb"><span class="tag">{c}</span><h4>{t}</h4><small>{v}</small></div></button>'

cards=""
for i,item in enumerate(reel,1):
  cards+=card(i,*item)

featured=[
("GMGN #GGC: gabbens calls a pump live","2112944849209188587","6,672 impressions"),
("GMGN #GGC: dev sold mid-stream","2113661778097762599","5,678 impressions"),
("GMGN #GGC: the random wallet that saved him","2114385119217885411","4,237 impressions"),
("GMGN #GGC: the sandwich","2114752831739642058","3,140 impressions"),
]
feat="".join(card(i,"videos",t,id,v,1) for i,(t,id,v) in enumerate(featured,1))

clips=[
("17 Oct","Top 6 traders get flown to London to compete for an Aston Martin","2111472684655677555",2802),
("17 Oct","Scharo bought the exact top, still finished Day 1 at #1","2111508066319425894",2912),
("18 Oct","Up $35K, watched it disappear; Scharo still finished +10K and #1","2111844656350715914",2887),
("18 Oct","Day 2 highlights: top 10 Chinese trader joins live; a player closes in on a Rolex","2111866274569445699",2943),
("19 Oct","108x on a memecoin, $5 to $551 live on stream","2112197667606364654",2633),
("19 Oct","Day 3 highlights: CryptoSunova London story; #1 trader up $20K in 3 days","2112219109899608345",2401),
("20 Oct","Scharo loses 205 SOL in one day and drops off the leaderboard","2112551269831197129",2051),
("20 Oct","Day 4 highlights: unnoticed trader jumps to #1 after a 10x; London trip fully paid plus $10K name tag","2112567746429161671",1273),
("21 Oct","Aston Martin falls behind after trade mistakes; still believes in a comeback","2112925226736755044",2299),
("21 Oct","0xgabbens calls a pump and pops champagne; zacktradez catches a long-waited coin","2112944849209188587",6672),
("22 Oct","Joeymoose says \"do not clip that\" live; clipped anyway, down almost 50%","2113284246483947839",2263),
("22 Oct","Joeymoose coin-flips a $10k ape and hunts for his ledger in a sock drawer; loopierr sold near 400k","2113299349459669296",2697),
("23 Oct","Kimchi QR-code hack/rug; another trader loses around 700 SOL","2113642492935405904",2912),
("23 Oct","gassy100x mid-stream as the dev sells and jumps to a new coin","2113661778097762599",5678),
("24 Oct","Trader sleeps on a 2.5x bag and wakes up down bad","2114003604570841332",2212),
("24 Oct","Danny turns $900 into $16.6K on one trade; sitting #1","2114019406267265030",1472),
("25 Oct","Why a $10M memecoin PnL still may not be cashable","2114367964631732365",2386),
("25 Oct","Down to $2k on a crime coin, then a random wallet saved him","2114385119217885411",4237),
("26 Oct","Last day of the qualifier: someone is driving off in an Aston Martin","2114736703382417438",2083),
("26 Oct","The sandwich clip: steps away for 5 minutes and misses a 3M runner","2114752831739642058",3140),
("10 Nov","Everyone warns Joey about getting robbed in London; Aston Martin still on the line","2120171306570432784",2419),
("10 Nov","Gas on starting from zero: voice acting, websites, a £6/hour job, then trading","2120187224889421980",1472),
("16 Nov","Losing a trading final to someone who is not even trading","2122385640511709286",2248),
("16 Nov","Moose shoutout for #1 negative PnL; Frisk leads buying cat coins","2122401062204113120",1400),
]
cli="".join(
  f'<a href="{X}{i}" target="_blank" rel="noopener"><span class="d">{d}</span><span>{t}</span><em>{imp:,}</em></a>'
  for d,t,i,imp in clips
)

ledger=[
("Ridima","Growth","I just started posting for Ridima (@myridima), a payment app, on 1 December 2026. In the first two days I brought them 55 users.",X+"2127664461049737272","55 users"),
("VOICE","Partnership","Paid partnership with @voicecc on Thinking out Loud: 10 trench takes on SocialCamp, then a follow-up. The announcement had 13,601 impressions as of 1 December 2026.",X+"2124161611027902944","paid"),
("Quip","Growth","Skill based physics games on Solana. 600+ signups from X into the game.","https://quip.gg/","2+ months"),
("GMGN","Clipper","24 clips from the @gmgnai #GGC Season 1 streams, 17 October to 16 November 2026. 65,492 impressions, 7,427 video views, 2,730 likes, 584 reposts and 1,199 replies, as of 30 November 2026.",X+"2112944849209188587","24 clips"),
("AgentOS","Content","Writing for @AgentOS_Tech. Studio, Apps, Primeflows, Vault, Chronos, explained like a system you can run.","https://x.com/AgentOS_Tech","content"),
("Bitget & OKX","Campaigns","Exchange campaign content on CT. Posts that travel in the replies.","https://x.com/Trextxxy","campaigns"),
("CardRadar","Content","Giftcard rating project. Check the card before you buy it.","https://x.com/Trextxxy","content"),
("Xora Finance","Long form","X Article: yield on XRP without locking the money away.",X+"2079482413256704005","8.2K views"),
("Aeterna","Brief","Infra for the agent era. Pulled people into the AMA.",X+"2090486499074547906","brief"),
("MOSS AI","Ambassador","Launch story for the Moss Agent Marketplace.",X+"2095407280434917570","ambassador"),
]
led="".join(f'<a class="lrow" href="{u}" target="_blank" rel="noopener"><span class="li">{i:02d}</span><b>{n}</b><span class="role">{r}</span><span class="ld">{d}</span><em>{m} ↗</em></a>' for i,(n,r,d,u,m) in enumerate(ledger,1))
collabs=[("VOICE","Partnership"),("Quip","Growth"),("GMGN","Clipper"),("AgentOS","Content"),("Bitget","Campaigns"),("OKX","Campaigns"),("Xora Finance","Long form"),("CardRadar","Content"),("MOSS AI","Ambassador"),("Aeterna","Content"),("ZoneX","Video"),("Ridima","Growth")]
col="".join(f'<div class="collab"><span class="mono">{n[0]}</span><div><b>{n}</b><small>{r}</small></div></div>' for n,r in collabs)
top=[
("How to use Grok to find the exact Web3 gig","2106987759005052941","23.6K"),
("bro with $5 portfolio is panicking about Binance and bybit hacks","2115915034891260360","19.1K"),
("Thinking out Loud is Official!!","2124161611027902944","13.6K"),
("How to create motion graphics using only Grok","2113510732142952921","10.5K"),
]
tp="".join(f'<a class="pst" href="{X}{i}" target="_blank" rel="noopener"><strong>{v}</strong><span>impressions</span><p>{t}</p></a>' for t,i,v in top)
tpl=open('tpl.html').read()
open('index.html','w').write(
  tpl.replace('__COL__',col)
     .replace('__CARDS__',cards)
     .replace('__LED__',led)
     .replace('__TOP__',tp)
     .replace('__FEATURED__',feat)
     .replace('__CLIPS__',cli)
)
print('built index.html')
