import streamlit as st
import random
import time
import re
import base64
from pathlib import Path

# Local image and theme helpers
from assets import load_card_images, artwork_url, load_theme, resolve_artwork
from PIL import Image
from statistics import median
from io import BytesIO


from html import escape
st.set_page_config(
    page_title="Sortilege | Mana of Realms",
    page_icon=" ",
    layout="wide"
)


@st.cache_data(show_spinner=False)
def cached_card_images():
    return load_card_images()

@st.cache_data(show_spinner=False)
def cached_theme(filename):
    return load_theme(filename)

def render_game_theme(filename):
    # Restore the original game themes, including the conversation background.
    st.markdown(cached_theme(filename), unsafe_allow_html=True)

# ENCHANTED FANTASY THEME — VISUAL ONLY

render_game_theme("theme_01.html")


# =====================================

# ACCESSIBILITY UPGRADE — LARGE FANTASY BATTLE UI

# =====================================

render_game_theme("theme_02.html")


# =====================================

# TRUE 2 x 2 FANTASY ANSWER CARDS — VISUAL ONLY

# =====================================

render_game_theme("theme_03.html")


# =====================================

# READABLE STATUS NOTICES AND SCOREBOARD

# =====================================

render_game_theme("theme_04.html")


# =====================================

# SCOREBOARD TOGGLE: SINGLE CLEAN BUTTON

# =====================================

render_game_theme("theme_05.html")


#FONT IN AGENTS (Yung nasa baba)
render_game_theme("theme_06.html")


# ANIMATED ENCHANTED LANDSCAPE (visual only)
render_game_theme("theme_07.html")

render_game_theme("theme_08.html")

render_game_theme("theme_09.html")

render_game_theme("theme_10.html")


# FEATURED SELECTED AGENT — larger portrait and readable hero panel
render_game_theme("theme_11.html")

render_game_theme("theme_12.html")

render_game_theme("theme_13.html")

render_game_theme("theme_14.html")

ORNATE_HEADING_ART = {'The Ultimate Calculus Adventure': resolve_artwork('ARTWORK_FILE:art_08.svg'), 'Choose Your Agent': resolve_artwork('ARTWORK_FILE:art_09.svg'), 'Choose Your Realm': resolve_artwork('ARTWORK_FILE:art_10.svg'), 'Choose Your Answer': resolve_artwork('ARTWORK_FILE:art_11.svg'), 'Realm Conquered': resolve_artwork('ARTWORK_FILE:art_12.svg'), 'The Ultimate Defender': resolve_artwork('ARTWORK_FILE:art_13.svg')}

render_game_theme("theme_15.html")

REALM_TITLE_ART = {'Limits Realm': resolve_artwork('ARTWORK_FILE:art_14.svg'), 'Algebraic Derivatives Realm': resolve_artwork('ARTWORK_FILE:art_15.svg'), 'Transcendental Functions Realm': resolve_artwork('ARTWORK_FILE:art_16.svg')}

render_game_theme("theme_16.html")

render_game_theme("theme_17.html")

render_game_theme("theme_18.html")

# Final button contrast: explicit paired foreground/background colors.
st.markdown(r"""<style>
.stApp [data-testid="stButton"] button, .stApp [data-testid="stFormSubmitButton"] button {
 background: #fff8ed !important; color: #35164f !important; border: 1px solid #b38acb !important;
 text-shadow: none !important;
}
.stApp [data-testid="stButton"] button *, .stApp [data-testid="stFormSubmitButton"] button * {
 color: #35164f !important; text-shadow: none !important; -webkit-text-fill-color: #35164f !important;
}
.stApp [data-testid="stButton"] button[kind="primary"], .stApp [data-testid="stFormSubmitButton"] button[kind="primary"],
.stApp .st-key-dd_world_map button, .stApp .st-key-maze_controls button, .stApp .st-key-maze_restart button, .stApp .st-key-dd_seal button {
 background: #482461 !important; color: #fff8ed !important;
}
.stApp [data-testid="stButton"] button[kind="primary"] *, .stApp [data-testid="stFormSubmitButton"] button[kind="primary"] *,
.stApp .st-key-dd_world_map button *, .stApp .st-key-maze_controls button *, .stApp .st-key-maze_restart button *, .stApp .st-key-dd_seal button * {
 color: #fff8ed !important; -webkit-text-fill-color: #fff8ed !important;
}
.stApp [data-testid="stButton"] button:disabled, .stApp [data-testid="stFormSubmitButton"] button:disabled {opacity:.65!important;}
.stApp [data-testid="stButton"] button:focus-visible {outline:3px solid #b78de3!important;outline-offset:3px!important;}
</style>""", unsafe_allow_html=True)


#GAME DATA


# Load agent portraits as embedded data URIs so Streamlit HTML cards can display them.
# Supports either "image/" or "images/" folders and case-insensitive filenames.
@st.cache_data(show_spinner=False)
def load_agent_portrait(filename):
    project_dir = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
    candidates = [
        project_dir / filename,
        project_dir / "image" / filename,
        project_dir / "images" / filename,
        Path.cwd() / "image" / filename,
        Path.cwd() / "images" / filename,
    ]
    target = None
    for candidate in candidates:
        if candidate.is_file():
            target = candidate
            break
    if target is None:
        # Search folders case-insensitively for the expected filename.
        for folder in (project_dir / "image", project_dir / "images", Path.cwd() / "image", Path.cwd() / "images", project_dir):
            if folder.is_dir():
                match = next((p for p in folder.iterdir() if p.is_file() and p.name.lower() == filename.lower()), None)
                if match:
                    target = match
                    break
    if target is None:
        st.warning(f"Portrait not found: {filename}. Put it in the image/ or images/ folder.")
        label = escape(filename.split(".")[0])
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="260" height="320" viewBox="0 0 260 320"><defs><radialGradient id="g"><stop stop-color="#9876c9"/><stop offset="1" stop-color="#24143d"/></radialGradient></defs><rect width="260" height="320" rx="32" fill="url(#g)"/><circle cx="130" cy="112" r="58" fill="#d7c5f3" opacity=".9"/><path d="M40 300 Q45 200 130 190 Q215 200 220 300" fill="#d7c5f3" opacity=".9"/><text x="130" y="290" text-anchor="middle" font-size="24" font-family="serif" fill="#fff">{label}</text></svg>'
        return "data:image/svg+xml;base64," + base64.b64encode(svg.encode("utf-8")).decode("utf-8")
    suffix = target.suffix.lower()
    mime = "image/png" if suffix == ".png" else "image/jpeg" if suffix in (".jpg", ".jpeg") else "image/webp" if suffix == ".webp" else "image/gif"
    encoded = base64.b64encode(target.read_bytes()).decode("utf-8")
    return f"data:{mime};base64,{encoded}"

AGENT_AVATARS = {
    "Aether": load_agent_portrait("Aether.png"),
    "Lyra": load_agent_portrait("Lyra.png"),
    "Kael": load_agent_portrait("Kael.png"),
}
REALM_GUIDES = {"Limits Realm": "Aether", "Algebraic Derivatives Realm": "Kael", "Transcendental Functions Realm": "Lyra"}
REALM_PORTAL_ART = {'Limits Realm': resolve_artwork('ARTWORK_FILE:art_17.svg'),
                    'Algebraic Derivatives Realm': resolve_artwork('ARTWORK_FILE:art_18.svg'),
                    'Transcendental Functions Realm': resolve_artwork('ARTWORK_FILE:art_19.svg')
                    }

AGENT_NAME_ART = {
    "Aether": load_agent_portrait("Aether_name.png"),
    "Lyra": load_agent_portrait("Lyra_name.png"),
    "Kael": load_agent_portrait("Kael_name.png"),
}
AGENTS = {
    "Aether": {
        "icon": "", "title": "Guardian of Calculus",
        "power": "Shield of Wisdom",
        "description": "Block two incorrect answers without penalties."
    },
    "Lyra": {
        "icon": "", "title": "Mystic of Knowledge",
        "power": "Oracle's Vision",
        "description": "Reveal useful hints for two different problems."
    },
    "Kael": {
        "icon": "", "title": "Warrior of Derivatives",
        "power": "Double Strike",
        "description": "Earn double XP on the next two correct answers."
    }
}
REALMS = {
    "Limits Realm": {
        "icon": "",
        "description": "Master limits and continuity.",
        "questions": [
            {
                'question': '\\lim_{x \\to 2}(3x^2+1)',
                'choices': ['10', '12', '13', '15'],
                'answer': '13',
                'hint': 'Substitute x = 2, square it, multiply by 3, then add 1.',
            },
            {
                'question': '\\lim_{x \\to 3}(2x^2-x+4)',
                'choices': ['19', '21', '22', '23'],
                'answer': '19',
                'hint': 'Substitute x = 3 into every term.',
            },
            {
                'question': '\\lim_{x \\to 1}\\frac{x^2-1}{x-1}',
                'choices': ['1', '2', '3', '4'],
                'answer': '2',
                'hint': 'Factor the numerator using difference of two squares.',
            },
            {
                'question': '\\lim_{x \\to 2}\\frac{x^2-4}{x-2}',
                'choices': ['2', '3', '4', '5'],
                'answer': '4',
                'hint': 'Factor the numerator, then cancel the common factor.',
            },
            {
                'question': '\\lim_{x \\to 0}(5x^2+3x+7)',
                'choices': ['5', '6', '7', '8'],
                'answer': '7',
                'hint': 'Substitute zero for x.',
            },
            {
                'question': '\\lim_{x \\to 4}(2x+5)',
                'choices': ['11', '12', '13', '14'],
                'answer': '13',
                'hint': 'Replace x with 4.',
            },
            {
                'question': '\\lim_{x \\to 3}\\frac{x^2-9}{x-3}',
                'choices': ['3', '5', '6', '9'],
                'answer': '6',
                'hint': 'Factor using difference of two squares.',
            },
            {
                'question': '\\lim_{x \\to 2}(x^3-2x+1)',
                'choices': ['3', '4', '5', '6'],
                'answer': '5',
                'hint': 'Substitute 2 into the polynomial.',
            },
            {
                'question': '\\lim_{x \\to 1}\\frac{x^2+3x-4}{x-1}',
                'choices': ['3', '4', '5', '6'],
                'answer': '5',
                'hint': 'Factor the numerator and cancel the common factor.',
            },
            {
                'question': '\\lim_{x \\to 2}\\frac{x^2+x-6}{x-2}',
                'choices': ['3', '4', '5', '6'],
                'answer': '5',
                'hint': 'Factor the numerator into two binomials.',
            },
        ]


    },


    "Algebraic Derivatives Realm": {

        "icon": "",

        "description": "Defeat enemies using differentiation.",

        "questions": [
            {
                'question': '\\frac{d}{dx}(5x^3+2x)',
                'choices': ['15x^2+2', '5x^2+2', '15x^3+2', '10x^2+2'],
                'answer': '15x^2+2',
                'hint': 'Multiply the exponent by the coefficient, then reduce the exponent by 1.',
            },
            {
                'question': '\\frac{d}{dx}(4x^2-7x+5)',
                'choices': ['8x+7', '8x-7', '4x-7', '8x-5'],
                'answer': '8x-7',
                'hint': 'Differentiate each term separately.',
            },
            {
                'question': '\\frac{d}{dx}(6x^4)',
                'choices': ['24x^3', '18x^3', '24x^4', '6x^3'],
                'answer': '24x^3',
                'hint': 'Multiply 6 by 4, then subtract 1 from the exponent.',
            },
            {
                'question': '\\frac{d}{dx}(3x^5-2x^3)',
                'choices': ['15x^4-6x^2', '15x^5-6x^3', '12x^4-6x^2', '15x^4-2x^2'],
                'answer': '15x^4-6x^2',
                'hint': 'Apply the power rule to both terms.',
            },
            {
                'question': '\\frac{d}{dx}(7x^2+9)',
                'choices': ['7x', '14x+9', '14x', '14x^2'],
                'answer': '14x',
                'hint': 'The derivative of a constant is zero.',
            },
            {
                'question': '\\frac{d}{dx}(2x^3+5x^2-4x)',
                'choices': ['6x^2+10x-4', '6x^2+5x-4', '4x^2+10x-4', '6x^3+10x^2-4'],
                'answer': '6x^2+10x-4',
                'hint': 'Differentiate all three terms using the power rule.',
            },
            {
                'question': '\\frac{d}{dx}((x+2)(x+3))',
                'choices': ['2x+6', '2x+5', 'x+5', '2x+3'],
                'answer': '2x+5',
                'hint': 'Expand the expression first, then differentiate.',
            },
            {
                'question': '\\frac{d}{dx}\\left(\\frac{x^2+1}{x}\\right)',
                'choices': ['1+\\frac{1}{x^2}', '2x+1', '1-\\frac{1}{x^2}', '2x-1'],
                'answer': '1-\\frac{1}{x^2}',
                'hint': 'Simplify by dividing each term by x before differentiating.',
            },
            {
                'question': '\\frac{d}{dx}((2x+1)^3)',
                'choices': ['3(2x+1)^2', '6(2x+1)^2', '2(2x+1)^2', '6(2x+1)^3'],
                'answer': '6(2x+1)^2',
                'hint': 'Use the chain rule. Multiply by the derivative of the inside function.',
            },
            {
                'question': '\\frac{d}{dx}(x^4-3x^2+2x-8)',
                'choices': ['4x^3-6x+2', '4x^3-3x+2', '4x^4-6x^2+2', '3x^3-6x+2'],
                'answer': '4x^3-6x+2',
                'hint': 'Apply the power rule to every variable term. The constant becomes zero.',
            },
        ]
    },


    "Transcendental Functions Realm": {
        "icon": "",
        "description": "Master trigonometric, exponential and logarithmic derivatives.",
        "questions": [
            {
                'question': '\\frac{d}{dx}(4\\sin x+3)',
                'choices': ['4\\sin x', '4\\cos x', '-4\\cos x', '4\\tan x'],
                'answer': '4\\cos x',
                'hint': 'The derivative of sine is cosine. The constant becomes zero.',
            },
            {
                'question': '\\frac{d}{dx}(5\\cos x-2)',
                'choices': ['5\\sin x', '5\\cos x', '-5\\sin x', '-5\\cos x'],
                'answer': '-5\\sin x',
                'hint': 'The derivative of cosine is negative sine.',
            },
            {
                'question': '\\frac{d}{dx}(2\\tan x+6)',
                'choices': ['2\\csc^2 x', '2\\sec x', '-2\\sec^2 x', '2\\sec^2 x'],
                'answer': '2\\sec^2 x',
                'hint': 'The derivative of tangent is secant squared.',
            },
            {
                'question': '\\frac{d}{dx}(3\\sin 4x)',
                'choices': ['3\\cos 4x', '12\\cos 4x', '-12\\cos 4x', '12\\sin 4x'],
                'answer': '12\\cos 4x',
                'hint': 'Use the chain rule and multiply by 4.',
            },
            {
                'question': '\\frac{d}{dx}(2\\cos 5x)',
                'choices': ['10\\sin 5x', '-2\\sin 5x', '-10\\sin 5x', '10\\cos 5x'],
                'answer': '-10\\sin 5x',
                'hint': 'Differentiate cosine, then multiply by 5 and 2.',
            },
            {
                'question': '\\frac{d}{dx}(7\\sin x-3\\cos x)',
                'choices': ['7\\cos x-3\\sin x', '7\\cos x+3\\sin x', '-7\\cos x+3\\sin x', '7\\sin x+3\\cos x'],
                'answer': '7\\cos x+3\\sin x',
                'hint': 'Differentiate both terms separately.',
            },
            {
                'question': '\\frac{d}{dx}(\\tan 3x)',
                'choices': ['3\\sec^2 3x', '\\sec^2 3x', '-3\\sec^2 3x', '3\\tan 3x'],
                'answer': '3\\sec^2 3x',
                'hint': 'Use the chain rule for the inside function 3x.',
            },
            {
                'question': '\\frac{d}{dx}(6\\cos 2x)',
                'choices': ['-6\\sin 2x', '12\\sin 2x', '-12\\sin 2x', '12\\cos 2x'],
                'answer': '-12\\sin 2x',
                'hint': 'Multiply the derivative of cosine by 6 and 2.',
            },
            {
                'question': '\\frac{d}{dx}(4\\tan 2x)',
                'choices': ['8\\sec^2 2x', '4\\sec^2 2x', '-8\\sec^2 2x', '8\\tan 2x'],
                'answer': '8\\sec^2 2x',
                'hint': 'Differentiate tangent and multiply by the derivative of 2x.',
            },
            {
                'question': '\\frac{d}{dx}(3\\sin 2x+4\\cos x)',
                'choices': ['6\\cos 2x+4\\sin x', '6\\cos 2x-4\\sin x', '3\\cos 2x-4\\sin x', '-6\\cos 2x+4\\sin x'],
                'answer': '6\\cos 2x-4\\sin x',
                'hint': 'Apply the chain rule to the first term and differentiate the second term.',
            },
        ]
    }
}


# =====================================
# Remove any accidental repeated problem statements within each realm.
for realm_data in REALMS.values():
    unique_questions = []
    seen_questions = set()
    for item in realm_data["questions"]:
        if item["question"] not in seen_questions:
            unique_questions.append(item)
            seen_questions.add(item["question"])
    realm_data["questions"] = unique_questions


# FINAL MYSTERY SENTENCE — one word is awarded after each realm.
# Each sentence contains exactly three words, one for each realm.
SENTENCE_BANK = [
    ["Knowledge", "opens", "doors"],
    ["Practice", "makes", "progress"],
    ["Curiosity", "fuels", "discovery"],
    ["Learning", "creates", "possibilities"],
    ["Courage", "conquers", "fear"],
]


# SESSION STATE
# =====================================
defaults = {

    "page": "agent",

    "agent": None,

    "realm": None,

    "question_index": 0,

    "score": 0,

    "correct_count": 0,

    "wrong_count": 0,

    "health": 100,

    "health_notice": "",

    "energy": 100,

    "energy_notice": "",

    "ult_active": False,
    "ult_owner": None,
    "ult_charges": 0,
    "ult_protected": None,
    "ult_blocked": [],
    "ult_cast_pending": False,
    "ult_notice": "",

    "power_used": False,

    "shield_used": False,

    "hint_visible": False,

    "answered": False,

    "last_correct": False,

    "last_points": 0,

    "completed": [],

    "sentence_words": None,
    "collected_words": {},
    "envelope_opened": {},
    "final_failed": False,
    "game_finished": False,

    "maze_position": [0, 0],

    "maze_moves": 0,

    "maze_completed": False,
    "maze_impact": False,
    "maze_orbs_collected": {},
    "maze_orb_effect": False,
    "maze_fatal": False,
    "match_level": 1,
    "match_cards": [],
    "match_flipped": [],
    "match_found": [],
    "match_moves": 0,
    "match_locked": False,

    # Realm catcher mini-game state
    "catch_round": 1,
    "catch_score": 0,
    "catch_lives": 3,
    "catch_shields": 0,
    "catch_lane": 1,
    "catch_object": None,
    "catch_object_lane": 1,
    "catch_message": "",
    "catch_won": False,
    "catch_failed": False,


    "attempts": 0

}


for key, value in defaults.items():

    if key not in st.session_state:

        st.session_state[key] = value


if not st.session_state.sentence_words:
    st.session_state.sentence_words = random.choice(SENTENCE_BANK)

if not st.session_state.maze_impact and (st.session_state.health <= 0 or st.session_state.energy <= 0):
    st.session_state.page = "game_over"


# Persistent audio component: MP3 files served by the component, not Base64.
import shutil
import tempfile
import hashlib
import streamlit.components.v1 as music_components

_AUDIO_HTML = '<!doctype html><html><body style="margin:0"><script>\nconst send=(type,extra={})=>parent.postMessage({isStreamlitMessage:true,type,...extra},\'*\');\nconst controller="(function(host){\\nconst doc=host.document;\\nif(host.__sortilegeMixer && host.__sortilegeMixer.version===7)return;\\nconst m=host.__sortilegeMixer={version:7,tracks:{},current:null,muted:false,volume:.55,jobs:new Map()};\\nconst button=doc.createElement(\'button\');button.textContent=\'Mute music\';button.style.cssText=\'position:fixed;bottom:18px;right:18px;z-index:2147483647;background:#38254e;color:#ffe6bc;border:1px solid #d7b77d;border-radius:22px;padding:9px 16px;cursor:pointer\';const panel=doc.createElement(\'div\');panel.style.cssText=\'position:fixed;bottom:18px;right:18px;z-index:2147483647;background:#38254e;color:#ffe6bc;border:1px solid #d7b77d;border-radius:16px;padding:10px 14px;font:14px Georgia;max-width:85vw\';button.style.cssText=\'background:#56366e;color:#ffe6bc;border:1px solid #d7b77d;border-radius:16px;padding:6px 12px;cursor:pointer\';const label=doc.createElement(\'label\');label.textContent=\'Music volume 55%\';label.style.display=\'block\';const slider=doc.createElement(\'input\');slider.type=\'range\';slider.min=0;slider.max=100;slider.value=55;slider.style.cssText=\'width:130px;accent-color:#d7b77d\';slider.setAttribute(\'aria-label\',\'Background music volume\');panel.append(label,slider,button);doc.body.append(panel);slider.oninput=()=>{m.volume=Number(slider.value)/100;label.textContent=\'Music volume \'+slider.value+\'%\';const a=m.tracks[m.current];if(a&&!m.muted){host.cancelAnimationFrame(m.jobs.get(a));a.volume=m.volume;}};\\nm.fade=(a,to,stop=false)=>{host.cancelAnimationFrame(m.jobs.get(a));const from=a.volume,start=host.performance.now();function tick(now){const t=Math.min(1,(now-start)/650);a.volume=from+(to-from)*t;if(t<1)m.jobs.set(a,host.requestAnimationFrame(tick));else{m.jobs.delete(a);if(stop)a.pause();}}m.jobs.set(a,host.requestAnimationFrame(tick));};\\nm.play=()=>{const a=m.tracks[m.current];if(!a||m.muted||a.ended||!a.paused)return;a.play().then(()=>{if(!m.muted&&m.tracks[m.current]===a){button.textContent=\'Mute music\';m.fade(a,m.volume);}}).catch(e=>{button.textContent=e.name===\'NotAllowedError\'?\'Mute music\':\'Music unavailable\';button.title=e.message+\' \'+a.src;});};\\nm.select=(name,sources)=>{for(const [key,url] of Object.entries(sources)){if(!m.tracks[key]){const a=doc.createElement(\'audio\');a.src=url;a.preload=\'auto\';a.autoplay=false;a.setAttribute(\'playsinline\',\'\');a.loop=/^(main|challenge|victory|conversation)/.test(key);a.volume=0;doc.body.append(a);m.tracks[key]=a;a.onerror=()=>{if(m.current===key){button.textContent=\'Music unavailable\';button.title=a.src;}};}}if(m.current===name){m.play();return;}const old=m.tracks[m.current];m.current=name;if(old)m.fade(old,0,true);const a=m.tracks[name];if(a){host.cancelAnimationFrame(m.jobs.get(a));try{a.currentTime=0;}catch(e){}a.volume=0;if(!m.muted){m.play();m.fade(a,m.volume);}}};\\nm.unlock=()=>{if(m.muted)return;try{if(!m.ctx){m.ctx=new (host.AudioContext||host.webkitAudioContext)();}if(m.ctx.state===\'suspended\')m.ctx.resume().catch(()=>{});}catch(e){}m.play();};\\nm.sound=(kind)=>{if(![\'letter\',\'realm\',\'correct\',\'wrong\',\'shield\',\'double\'].includes(kind)||m.muted)return;m.unlock();if(!m.ctx)return;const c=m.ctx,t=c.currentTime;if([\'correct\',\'wrong\',\'shield\',\'double\'].includes(kind)){const notes={correct:[880,1175,1568,2093],wrong:[180,135],shield:[330,660,990],double:[660,880,1175,1568,2093,2637]}[kind];notes.forEach((f,i)=>{const o=c.createOscillator(),g=c.createGain(),a=t+i*(kind===\'wrong\'?.17:.055),d=kind===\'wrong\'?.12:.48;o.type=kind===\'wrong\'?\'triangle\':\'sine\';o.frequency.value=f;g.gain.setValueAtTime(.0001,a);g.gain.exponentialRampToValueAtTime(.09,a+.012);g.gain.exponentialRampToValueAtTime(.0001,a+d);o.connect(g);g.connect(c.destination);o.start(a);o.stop(a+d+.02);});return;}(kind===\'realm\'?[196,294,392,587,784,1175]:[784,1047,1319,1568,2093,2637]).forEach((f,i)=>{const o=c.createOscillator(),g=c.createGain(),start=t+i*(kind===\'realm\'?.095:.065);o.frequency.value=f;g.gain.setValueAtTime(.0001,start);g.gain.exponentialRampToValueAtTime(.065,start+.008);g.gain.exponentialRampToValueAtTime(.0001,start+.85);o.connect(g);g.connect(c.destination);o.start(start);o.stop(start+.87);});};\\ndoc.addEventListener(\'click\',e=>{if(panel.contains(e.target))return;m.unlock();const el=e.target.closest?.(\'button,summary\');if(!el||el.disabled)return;if((el.matches(\'details.dd-post > summary\')&&!el.parentElement.open)||/^(Open Envelope|Reveal the enchanted letter)$/i.test(el.textContent.trim()))m.sound(\'letter\');else if(el.textContent.trim()===\'Travel to waypoint\')m.sound(\'realm\');},true);doc.addEventListener(\'keydown\',m.unlock,true);doc.addEventListener(\'pointerdown\',e=>{if(e.target!==button)m.unlock();},true);doc.addEventListener(\'touchend\',e=>{if(e.target!==button)m.unlock();},true);\\nbutton.onclick=()=>{const a=m.tracks[m.current];m.muted=!m.muted;button.textContent=m.muted?\'Unmute music\':\'Mute music\';if(m.muted){for(const x of Object.values(m.tracks))m.fade(x,0,true);}else{m.unlock();if(a)m.fade(a,m.volume);}};\\n})(window);";\nwindow.addEventListener(\'message\',e=>{if(e.source!==parent||e.data?.type!==\'streamlit:render\')return;const args=e.data.args;try{if(window.frameElement)window.frameElement.setAttribute(\'allow\',\'autoplay\');if(!parent.__sortilegeMixer||parent.__sortilegeMixer.version!==7){const script=parent.document.createElement(\'script\');script.textContent=controller;parent.document.body.append(script);script.remove();}const urls={};for(const [k,v] of Object.entries(args.sources))urls[k]=new URL(v,location.href).href;parent.__sortilegeMixer.select(args.track,urls);const mixer=parent.__sortilegeMixer;if(args.answer_sound && mixer.lastAnswerSound!==args.answer_sound.id){mixer.lastAnswerSound=args.answer_sound.id;mixer.sound(args.answer_sound.kind);}const d=parent.document;let style=d.getElementById(\'sortilege-stable-hud-css\');if(!style){style=d.createElement(\'style\');style.id=\'sortilege-stable-hud-css\';style.textContent=args.hud_css.replace(/<\\/?style>/g,\'\')+\' .dd-hud-fill{transition:width .22s ease,background-color .22s ease;} #sortilege-stable-hud{opacity:1!important;animation:none!important;transform:none!important;}\';d.head.append(style);}const template=d.createElement(\'template\');template.innerHTML=args.hud_markup;const next=template.content.firstElementChild;let hud=d.getElementById(\'sortilege-stable-hud\');if(!hud){hud=next;hud.id=\'sortilege-stable-hud\';d.body.append(hud);}else{const oldItems=hud.querySelectorAll(\'.dd-hud-item\'),newItems=next.querySelectorAll(\'.dd-hud-item\');newItems.forEach((item,i)=>{const old=oldItems[i];if(!old)return;old.setAttribute(\'aria-label\',item.getAttribute(\'aria-label\'));for(const sel of [\'.dd-hud-number\',\'.dd-hud-note\']){const a=old.querySelector(sel),b=item.querySelector(sel);if(a.textContent!==b.textContent)a.textContent=b.textContent;}const a=old.querySelector(\'.dd-hud-fill\'),b=item.querySelector(\'.dd-hud-fill\');a.style.width=b.style.width;a.style.background=b.style.background;});}send(\'streamlit:setFrameHeight\',{height:1});}catch(err){document.body.textContent=\'Audio controller error: \'+err.message;send(\'streamlit:setFrameHeight\',{height:45});}});\nsend(\'streamlit:componentReady\',{apiVersion:1});send(\'streamlit:setFrameHeight\',{height:1});\n</script></body></html>'

@st.cache_resource(show_spinner=False)
def prepare_audio_component(project):
    root = Path(project)
    folder = Path(tempfile.gettempdir()) / ("sortilege_audio_" + hashlib.sha256((project + _AUDIO_HTML).encode()).hexdigest()[:16])
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "index.html").write_text(_AUDIO_HTML, encoding="utf-8")
    sources, missing = {}, []
    for name in ("main.mp3", "challenges.mp3", "victory.mp3", "defeat.mp3"):
        src = root / "music" / name
        if name == "challenges.mp3" and not src.is_file():
            src = root / "music" / "challenge.mp3"
        if not src.is_file():
            missing.append(name)
            continue
        dst = folder / name
        if not dst.exists() or dst.stat().st_mtime_ns != src.stat().st_mtime_ns or dst.stat().st_size != src.stat().st_size:
            shutil.copy2(src, dst)
        sources[name] = name + "?v=" + str(src.stat().st_mtime_ns)
    src = root / "music" / "conversation.mp3"
    if src.is_file():
        shutil.copy2(src, folder / src.name)
        sources[src.name] = src.name + "?v=" + str(src.stat().st_mtime_ns)
    return str(folder), sources, missing

def render_background_music(hud_css, hud_markup):
    page = st.session_state.page
    track = ("defeat.mp3" if page == "game_over" or (page == "final_sentence" and st.session_state.final_failed)
             else "victory.mp3" if page == "victory" or (page == "final_sentence" and st.session_state.game_finished)
             else "main.mp3" if page in ("agent", "realm") else "challenges.mp3")
    folder, sources, missing = prepare_audio_component(str(Path(__file__).resolve().parent))
    if page == "victory" and "conversation.mp3" in sources and st.session_state.get("dd_dialogue_" + str(st.session_state.realm), 0) < 5:
        track = "conversation.mp3"
    if missing:
        st.warning("Missing music: " + ", ".join(missing))
    component = music_components.declare_component("sortilege_audio_stable_v8", path=folder)
    component(track=track, sources=sources, hud_css=hud_css, hud_markup=hud_markup, answer_sound=st.session_state.pop("answer_sound_pending", None), key="sortilege_audio_controller", default=None)


def queue_answer_sound(kind):
    import uuid
    st.session_state.answer_sound_pending = {"id": uuid.uuid4().hex, "kind": kind}

def change_page(page):

    st.session_state.page = page

    st.rerun()


def cast_ultimate(agent_name, power):
    import streamlit.components.v1 as components
    portrait = AGENT_AVATARS[agent_name]
    color = {"Aether":"#91e8ff", "Lyra":"#e5a0ff", "Kael":"#ffd18a"}[agent_name]
    particles = "".join(f'<i style="--a:{i*15}deg;--d:{i%5*.09}s"></i>' for i in range(24))
    components.html(f'''<style>
    body{{margin:0;background:transparent}} .cast{{position:relative;height:330px;overflow:hidden;text-align:center;color:#fff4d6;background:radial-gradient(ellipse,{color}55,#251331 70%);border-radius:22px;animation:appear .4s both}}
    .cast img{{position:absolute;left:50%;top:25px;width:230px;height:250px;object-fit:contain;transform:translateX(-50%);filter:drop-shadow(0 0 22px {color});animation:lift 1.8s ease both}}
    .ring{{position:absolute;left:50%;top:46%;width:220px;height:220px;margin:-110px;border:4px double {color};border-radius:50%;box-shadow:0 0 25px {color},inset 0 0 20px {color};animation:spin 2s ease-out both}}
    .ring:after{{content:'';position:absolute;inset:24px;border:2px dashed {color};transform:rotate(45deg)}}
    i{{position:absolute;left:50%;top:46%;width:7px;height:7px;background:white;box-shadow:0 0 12px 4px {color};border-radius:50%;animation:burst 1.4s var(--d) both}}
    h2{{position:absolute;bottom:8px;width:100%;font:italic bold 26px Georgia;text-shadow:0 0 12px {color}}}
    @keyframes appear{{from{{opacity:0}}to{{opacity:1}}}} @keyframes lift{{0%{{opacity:0;transform:translate(-50%,25px) scale(.8)}}60%{{transform:translate(-50%,-8px) scale(1.08)}}100%{{transform:translate(-50%,0)}}}} @keyframes spin{{from{{transform:rotate(0) scale(.2);opacity:0}}to{{transform:rotate(240deg) scale(1.15);opacity:1}}}} @keyframes burst{{0%{{transform:rotate(var(--a)) translateX(0);opacity:0}}40%{{opacity:1}}100%{{transform:rotate(var(--a)) translateX(150px);opacity:0}}}} @media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
    </style><div class="cast"><div class="ring"></div><img src="{portrait}" alt="{escape(agent_name)}">{particles}<h2>{escape(agent_name)} — {escape(power)}</h2></div>''', height=340)


def reset_challenge():


    st.session_state.question_index = 0


    st.session_state.power_used = False


    st.session_state.ult_protected = None
    st.session_state.ult_blocked = []


    st.session_state.shield_used = False


    st.session_state.hint_visible = False


    st.session_state.answered = False


    st.session_state.last_correct = False


    st.session_state.last_points = 0


    st.session_state.attempts = 0


# GAME HEADER — SORTILEGE: MANA OF REALMS
st.markdown(r"""<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700;900&family=Great+Vibes&display=swap');
.sortilege-header{position:relative;isolation:isolate;text-align:center;width:100%;max-width:1200px;margin:0 auto 30px;padding:34px 0 24px;overflow:visible;background:transparent!important;}
.sortilege-aura{position:absolute;z-index:-1;inset:-15% 5% 0;background:radial-gradient(ellipse,#d8a3ff44,transparent 67%);pointer-events:none;animation:sortilege-breathe 5s ease-in-out infinite;}
.sortilege-logo{display:block!important;width:100%!important;max-width:1100px!important;height:auto!important;max-height:330px!important;object-fit:contain;margin:0 auto!important;border:0!important;border-radius:0!important;background:transparent!important;box-shadow:none!important;filter:drop-shadow(0 0 12px #e9baff88) drop-shadow(0 0 28px #dca3ff66);animation:sortilege-breathe 5s ease-in-out infinite;}
.sortilege-word{font-family:'Great Vibes','Brush Script MT',cursive!important;font-size:clamp(72px,15vw,190px)!important;font-weight:400!important;line-height:1.35;letter-spacing:0;color:#ffe7bc!important;text-shadow:0 2px 3px #40234e,0 0 15px #e0a6ef,0 0 35px #b77be8;animation:sortilege-breathe 5s ease-in-out infinite;padding:0 12px;}
.sortilege-subtitle{font-family:'Cinzel',Georgia,serif!important;font-size:clamp(15px,3vw,34px)!important;font-weight:700;letter-spacing:.24em;color:#fff0ca!important;text-shadow:0 2px 4px #351c48,0 0 12px #e5a4ff;line-height:1.6;}
.sortilege-divider{display:flex;align-items:center;justify-content:center;gap:15px;margin:8px auto;width:72%;color:#ffe5ae;font-size:24px;text-shadow:0 0 12px #ffdc9a;}
.sortilege-divider:before,.sortilege-divider:after{content:'';height:1px;flex:1;background:linear-gradient(90deg,transparent,#f7d6a0,transparent);}
.sortilege-star{position:absolute;pointer-events:none;color:#fff0c4;font-size:var(--size);text-shadow:0 0 9px #fff,0 0 18px #d6a2ff;animation:sortilege-twinkle 3s var(--delay) ease-in-out infinite;}
@keyframes sortilege-breathe{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}
@keyframes sortilege-twinkle{0%,100%{opacity:.25;transform:scale(.65)}50%{opacity:1;transform:scale(1.15)}}
[data-stale="true"]:has(.sortilege-header){opacity:1!important;transition:none!important;}
.sortilege-header,.sortilege-word,.sortilege-aura{backface-visibility:hidden;}
.sortilege-word,.sortilege-aura{will-change:transform;}
@media(prefers-reduced-motion:reduce){.sortilege-header *{animation:none!important}}
</style>""", unsafe_allow_html=True)
_title_markup = '<div class="sortilege-word">Sortilege</div>'
_stars = "".join(f'<span aria-hidden="true" class="sortilege-star" style="left:{x}%;top:{y}%;--size:{size}px;--delay:{i * -.37}s">✧</span>' for i,(x,y,size) in enumerate([(3,22,24),(12,8,15),(22,75,13),(37,3,14),(63,5,18),(80,72,14),(91,12,19),(97,45,26)]))
st.markdown(f'<div class="sortilege-header"><div class="sortilege-aura"></div>{_stars}{_title_markup}<div class="sortilege-divider" aria-hidden="true">◇</div><div class="sortilege-subtitle">MANA OF REALMS</div></div>', unsafe_allow_html=True)

# COMPACT ALWAYS-VISIBLE GAME HUD
# These are the same session-state values used by the original game.

health_value = max(0, min(100, st.session_state.health))

energy_value = max(0, min(100, st.session_state.energy))

score = st.session_state.score

correct = st.session_state.correct_count

wrong = st.session_state.wrong_count

total_answers = correct + wrong

accuracy = round(correct / total_answers * 100) if total_answers else 0


score = max(0, min(100, score))
if score < 25:
    rank = "Calculus Apprentice"
elif score < 50:
    rank = "Realm Explorer"
elif score < 75:
    rank = "Calculus Warrior"
else:
    rank = "Legendary Defender"

progress = score
progress_label = f"{score} / 100 XP"

health_color = "#34d399" if health_value > 60 else ("#fbbf24" if health_value > 25 else "#fb7185")

energy_color = "#60a5fa" if energy_value >= 50 else ("#fbbf24" if energy_value >= 30 else "#fb7185")

ult_status = (f"ULT ACTIVE · {st.session_state.ult_charges} charges left" if st.session_state.ult_charges or st.session_state.ult_protected is not None else "ULT READY" if score >= 100 and health_value >= 75 and energy_value >= 75 else "Recharge: 100 XP / 75 HP / 75 EP")


# Fixed top HUD stays visible even when scrolling through long questions.


# Persistent HUD is rendered by the existing browser audio component.
_hud_css = '\n<style>\n/* Give the fixed HUD enough room without obscuring the page title. */\n.main .block-container, [data-testid="stMainBlockContainer"] {\n    padding-top: 7.5rem !important;\n}\n\n\n.dd-hud {\n    position: fixed;\n    top: 0;\n    left: 0;\n    right: 0;\n    z-index: 999999;\n    background: linear-gradient(110deg, #261236, #522064 55%, #8d3276);\n    border-bottom: 2px solid #efb3db;\n    box-shadow: 0 5px 18px rgba(0,0,0,.35);\n    color: #fff;\n    padding: 11px max(14px, calc((100vw - 1100px)/2));\n    font-family: system-ui, sans-serif;\n\n\n}\n\n.dd-hud-grid { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 12px; }\n.dd-hud-item {\n    min-width: 0;\n    padding: 9px 12px;\n    border-radius: 13px;\n    border: 1px solid rgba(255,255,255,.25);\n    background: rgba(255,255,255,.09);\n}\n\n\n.dd-hud-line { display: flex; align-items: center; justify-content: space-between; gap: 8px; }\n.dd-hud-label { font-weight: 800; font-size: 14px; letter-spacing: .3px; }\n\n\n.dd-hud-number { font-weight: 900; font-size: 19px; white-space: nowrap; }\n\n\n.dd-hud-track { height: 9px; margin-top: 7px; background: rgba(255,255,255,.2); border-radius: 20px; overflow: hidden; }\n\n\n.dd-hud-fill { height: 100%; border-radius: 20px; }\n\n\n.dd-hud-note { font-size: 11px; margin-top: 5px; opacity: .92; }\n\n\n@media (max-width: 640px) {\n\n\n    .dd-hud { padding: 8px 6px; }\n\n\n    .dd-hud-grid { gap: 5px; }\n\n\n    .dd-hud-item { padding: 7px 5px; border-radius: 9px; }\n\n\n    .dd-hud-label { font-size: 11px; }\n\n\n    .dd-hud-number { font-size: 13px; }\n\n\n    .dd-hud-note { font-size: 9px; }\n\n\n    .main .block-container, [data-testid="stMainBlockContainer"] { padding-top: 7.1rem !important; }\n\n\n}\n\n\n</style>\n\n\n'
_hud_markup = "".join(line.strip() for line in f"""

<div class="dd-hud" role="status" aria-label="Live player statistics">

  <div class="dd-hud-grid">

    <div class="dd-hud-item" aria-label="Health {health_value} out of 100">

      <div class="dd-hud-line"><span class="dd-hud-label">HEALTH</span><span class="dd-hud-number">{health_value}/100</span></div>

      <div class="dd-hud-track"><div class="dd-hud-fill" style="width:{health_value}%;background:{health_color};"></div></div>

      <div class="dd-hud-note">+10 correct · −10 wrong</div>

    </div>

    <div class="dd-hud-item" aria-label="Energy {energy_value} out of 100">

      <div class="dd-hud-line"><span class="dd-hud-label">ENERGY</span><span class="dd-hud-number">{energy_value}/100</span></div>

      <div class="dd-hud-track"><div class="dd-hud-fill" style="width:{energy_value}%;background:{energy_color};"></div></div>

      <div class="dd-hud-note">{ult_status} · ULT costs 50</div>

    </div>

    <div class="dd-hud-item" aria-label="Total score {score} experience points">

      <div class="dd-hud-line"><span class="dd-hud-label">SCORE</span><span class="dd-hud-number">{score} XP</span></div>

      <div class="dd-hud-track"><div class="dd-hud-fill" style="width:{progress}%;background:#ffe18d;"></div></div>

      <div class="dd-hud-note">{correct} correct · {wrong} wrong · {accuracy}% accuracy</div>

    </div>

  </div>

</div>

""".splitlines())
st.markdown(_hud_css, unsafe_allow_html=True)
render_background_music(_hud_css, _hud_markup)

# Keep existing feedback notifications, but remove the bulky battery panels.


if st.session_state.health_notice:


    st.markdown(

        f'<div class="dd-game-notice health" role="status">'

        f''

        f'<span>{escape(st.session_state.health_notice)}</span></div>',

        unsafe_allow_html=True,

    )


    st.session_state.health_notice = ""


if st.session_state.energy_notice:


    st.markdown(

        f'<div class="dd-game-notice energy" role="status">'

        f''

        f'<span>{escape(st.session_state.energy_notice)}</span></div>',

        unsafe_allow_html=True,

    )


    st.session_state.energy_notice = ""





# =====================================


# PAGE 1: AGENT SELECTION


# =====================================


@st.cache_data(show_spinner=False)
def build_realm_maze(realm_name, size=14):
    """Create a deterministic, solvable 14x14 maze with a distinct layout per realm."""
    seed = sum((i + 1) * ord(ch) for i, ch in enumerate(realm_name))
    rng = random.Random(seed)
    maze = [["#" for _ in range(size)] for _ in range(size)]
    maze[1][1] = "S"
    stack = [(1, 1)]
    visited = {(1, 1)}
    directions = [(0, 2), (0, -2), (2, 0), (-2, 0)]

    while stack:
        r, c = stack[-1]
        shuffled = directions[:]
        rng.shuffle(shuffled)
        options = []
        for dr, dc in shuffled:
            nr, nc = r + dr, c + dc
            if 1 <= nr < size - 1 and 1 <= nc < size - 1 and (nr, nc) not in visited:
                options.append((nr, nc, dr, dc))
        if options:
            nr, nc, dr, dc = options[0]
            maze[r + dr // 2][c + dc // 2] = "."
            maze[nr][nc] = "."
            visited.add((nr, nc))
            stack.append((nr, nc))
        else:
            stack.pop()

    # Connect the final carved cell to the bottom-right exit on even-sized boards.
    maze[size - 3][size - 2] = "."
    maze[size - 2][size - 2] = "."
    maze[size - 1][size - 2] = "."
    maze[size - 1][size - 1] = "E"
    return maze


# Sparkle celebration replaces the default balloon animation.
st.markdown("""
<style>
.dd-sparkles {
    text-align:center; padding:12px; margin:10px 0;
    color:#ffe7a6; font-size:2rem; letter-spacing:.5rem;
    text-shadow:0 0 8px #ffe7a6, 0 0 20px #c58aff;
    animation:dd-twinkle 1.2s ease-in-out infinite alternate;
}
@keyframes dd-twinkle {
    from {opacity:.55; transform:scale(.98)}
    to {opacity:1; transform:scale(1.04)}
}
</style>
""", unsafe_allow_html=True)


def realm_conversation(realm, agent):
    """Show a click-through conversation before the sealed envelope reward."""
    key = "dd_dialogue_" + realm
    step = st.session_state.get(key, 0)
    lines = [
        ("Sorcerer", f"You did it, {agent}! The seal of {realm} has finally shattered."),
        (agent, "The trials were not easy, but every answer and every step brought my magic closer to awakening."),
        ("Sorcerer", "Your courage has restored a spark of your power. I have sealed the forgotten word in this envelope."),
        (agent, "An enchanted envelope! Could it contain the word we have been searching for?"),
        ("Sorcerer", "Open the envelope, Traveler. Keep the secret word safe until all three realms are restored."),
    ]
    if step >= len(lines):
        return True
    speaker, dialogue = lines[step]
    # Dedicated Sorcerer portrait for post-matching dialogue.
    sorcerer = load_agent_portrait("Sorcerer.png")
    portrait = AGENT_AVATARS[agent]
    dialogue_css = """<style>
    .dd-vn{max-width:900px;margin:20px auto 0;position:relative;animation:dd-vn-in .5s ease both}
    .dd-vn-stage{position:relative;display:flex;align-items:stretch;justify-content:space-around;height:clamp(220px,48vw,420px);border:6px solid #d8b477;border-radius:36px;background:radial-gradient(ellipse at center,#855b98,#30203e 75%);box-shadow:0 0 25px #c99af344;overflow:hidden;padding:18px 18px 12px;box-sizing:border-box}
    .dd-vn-stage:before{content:'';position:absolute;inset:9px;border:2px solid #d8b47799;border-radius:25px;pointer-events:none}
    .dd-vn-person{position:relative;width:48%;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;min-width:0;opacity:.78;filter:brightness(.85)}
    .dd-vn-person.active{opacity:1;filter:drop-shadow(0 0 14px #eac5ff)}
    .dd-vn-person img{width:100%!important;height:calc(100% - 32px)!important;min-height:0;object-fit:contain;object-position:center bottom;border:0!important;box-shadow:none!important;background:transparent!important}
    .dd-vn-person.active img{animation:dd-vn-breathe 3s ease-in-out infinite}
    .dd-vn-label{color:#fff0ce!important;font-size:clamp(12px,2.2vw,21px);text-transform:uppercase;text-align:center;line-height:30px;white-space:nowrap}
    .dd-vn-name{display:block;padding:12px 16px 0;color:#63415c!important;font-weight:bold;font-size:clamp(18px,2.4vw,24px)}
    .dd-vn-paper{margin-top:12px;background:#e9cda0;border:1px solid #c6a16d;border-radius:10px;overflow:hidden;box-shadow:0 0 18px #e4bb8844}
    .dd-vn-text{margin:12px 16px 0;padding:18px 0 12px;border-top:1px solid #ad8657;color:#503345!important;font-size:clamp(17px,2.2vw,23px);line-height:1.55;min-height:130px;animation:dd-vn-in .4s ease both}
    .dd-vn-progress{text-align:left;font-size:14px;color:#765273!important;padding:0 16px 12px}
    .dd-vn-star{position:absolute;width:22px;height:22px;background:#ffe8ad;clip-path:polygon(50% 0,64% 36%,100% 50%,64% 64%,50% 100%,36% 64%,0 50%,36% 36%);filter:drop-shadow(0 0 8px #f9d990);animation:dd-vn-glint 1.8s infinite alternate;pointer-events:none}
    .st-key-dd_vn_continue{max-width:900px;margin:auto;display:flex;align-items:flex-end}
    .st-key-dd_vn_continue button{background:#fff5e3!important;color:#51344b!important;border:1px solid #ad8657!important;border-radius:30px!important;min-height:42px!important}
    @keyframes dd-vn-in{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
    @keyframes dd-vn-breathe{50%{transform:translateY(-5px)}}
    @keyframes dd-vn-glint{from{opacity:.25;transform:scale(.7)}to{opacity:1;transform:scale(1.2)}}
    @media(prefers-reduced-motion:reduce){.dd-vn,.dd-vn-person.active,.dd-vn-text,.dd-vn-star{animation:none!important}}
    </style>"""
    left = "active" if speaker == agent else ""
    right = "active" if speaker == "Sorcerer" else ""
    stars = "".join(f'<span class="dd-vn-star" style="left:{x}%;top:{y}%;animation-delay:{i*.25}s"></span>' for i,(x,y) in enumerate([(8,12),(23,27),(40,12),(54,26),(73,12),(89,26)]))
    dialogue_html = f'''<div class="dd-vn"><div class="dd-vn-stage">{stars}<div class="dd-vn-person {left}"><img src="{portrait}" alt="{escape(agent)}"><div class="dd-vn-label">{escape(agent)}</div></div><div class="dd-vn-person {right}"><img src="{sorcerer}" alt="Sorcerer"><div class="dd-vn-label">Sorcerer</div></div></div><div class="dd-vn-paper"><div class="dd-vn-name">{escape(speaker)}</div><div class="dd-vn-text">{escape(dialogue)}</div><div class="dd-vn-progress">{step+1} / {len(lines)}</div></div></div>'''
    import streamlit.components.v1 as components
    st.markdown(dialogue_css + dialogue_html, unsafe_allow_html=True)
    with st.container(key="dd_vn_continue"):
        _, next_col = st.columns([3, 1])
        with next_col:
            if st.button("Receive Envelope" if step == len(lines)-1 else "Continue", key=key+"_next", use_container_width=True):
                st.session_state[key] = step + 1
                st.rerun()
    return False


def envelope_reward(realm, word):
    opened = st.session_state.setdefault("envelope_opened", {})
    is_open = opened.get(realm) == word
    envelope_css = """<style>
    .realm-envelope{max-width:440px;margin:24px auto;text-align:center;perspective:900px;color:#ffe9bf!important}
    .realm-envelope .packet{position:relative;width:min(290px,85%);height:180px;margin:24px auto;filter:drop-shadow(0 8px 12px #24142e88);background:#d9b78b;border:2px solid #ad8055;border-radius:8px;perspective:700px}
    .realm-envelope .fold{position:absolute;inset:0;background:linear-gradient(140deg,#f9e6c2,#d7b389);clip-path:polygon(0 0,50% 58%,100% 0,100% 100%,0 100%);z-index:2}
    .realm-envelope .flap{position:absolute;inset:0;background:linear-gradient(#f8e3bf,#c9a475);clip-path:polygon(0 0,100% 0,50% 65%);transform-origin:top;z-index:3}
    .realm-envelope .seal{position:absolute;top:48%;left:50%;transform:translate(-50%,-50%);width:48px;height:48px;border-radius:50%;background:radial-gradient(circle,#a75b70,#672e4d);border:3px double #d6a17a;color:#ffe2a9;display:grid;place-items:center;font-size:26px;z-index:4}
    .realm-envelope.open .seal{animation:seal-away .35s both}
    .realm-envelope.open .flap{animation:flap-open .7s .25s both}
    .realm-envelope .paper{background:linear-gradient(110deg,#e8cba4,#fff3d7,#e8cba4);border:4px double #ad8055;border-radius:5px;padding:24px;color:#51334e!important;transform-origin:top;animation:paper-reveal .8s .75s both}
    .realm-envelope .word{font-family:'Great Vibes','Brush Script MT',cursive!important;font-size:clamp(38px,7vw,66px);color:#51334e!important;line-height:1.4}
    @keyframes seal-away{to{opacity:0;transform:translate(-50%,-50%) scale(.5)}}
    @keyframes flap-open{to{transform:rotateX(175deg);z-index:1}}
    @keyframes paper-reveal{from{opacity:0;transform:translateY(-35px) scaleY(.15)}to{opacity:1;transform:none}}
    @media(prefers-reduced-motion:reduce){.realm-envelope *{animation-duration:.01s!important;animation-delay:0s!important}}
    </style>"""
    paper = f'<div class="paper"><small>THE SECRET WORD OF {escape(str(realm)).upper()}</small><div class="word">{escape(str(word))}</div><small>Keep this word for the final mystery.</small></div>' if is_open else ''
    envelope_html = f'<div class="realm-envelope {"open" if is_open else ""}"><div>{"Your secret word" if is_open else "You received a sealed envelope"}</div><div class="packet"><div class="fold"></div><div class="flap"></div><div class="seal">✦</div></div>{paper}</div>'
    import streamlit.components.v1 as components
    components.html(envelope_css + '<style>body{margin:0;background:transparent;font-family:Georgia,serif}</style>' + envelope_html, height=460 if is_open else 280, scrolling=False)
    if not is_open:
        if st.button("Open Envelope", key="open_realm_envelope_" + str(realm), use_container_width=True):
            opened[realm] = word
            st.rerun()
    return is_open


def sparkle_effect():
    st.markdown(
        '<div class="dd-sparkles" role="status" aria-label="Sparkles">✦ ✧ ✦ ✧ ✦</div>',
        unsafe_allow_html=True
    )



# Adventure presentation layer; original game rules remain below.
st.markdown('<style>\n.dd-letter{background:linear-gradient(115deg,#f3e2c7,#d9b9db 55%,#f1ddc4);color:#362044!important;padding:28px 34px;margin:12px auto 24px;max-width:850px;clip-path:polygon(0 3%,5% 1%,10% 3%,17% 0,24% 2%,32% 0,40% 2%,49% 0,57% 2%,66% 0,75% 2%,84% 0,92% 2%,100% 0,99% 25%,100% 50%,98% 75%,100% 98%,91% 96%,83% 100%,74% 97%,65% 100%,56% 98%,47% 100%,38% 97%,29% 100%,20% 97%,10% 100%,0 97%,1% 70%,0 45%,1% 20%);line-height:1.65;font-size:1.08rem;}\n.dd-letter h3,.dd-letter p,.dd-letter b,.dd-letter small{color:#362044!important;background:none!important;text-shadow:none!important;}\n.dd-letter h3{border-bottom:1px solid #9d739f;padding-bottom:10px;}\n.dd-letter small{letter-spacing:.12em;}\n.st-key-dd_world_map{background: url("data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAxMDAwIDUyMCIgcHJlc2VydmVBc3BlY3RSYXRpbz0ibm9uZSI+PGRlZnM+PHJhZGlhbEdyYWRpZW50IGlkPSJza3kiPjxzdG9wIHN0b3AtY29sb3I9IiM3MzUzOTciLz48c3RvcCBvZmZzZXQ9IjEiIHN0b3AtY29sb3I9IiMyMTE0MmYiLz48L3JhZGlhbEdyYWRpZW50PjxsaW5lYXJHcmFkaWVudCBpZD0ibGFuZCIgeDI9IjAiIHkyPSIxIj48c3RvcCBzdG9wLWNvbG9yPSIjYTU4YWMwIi8+PHN0b3Agb2Zmc2V0PSIxIiBzdG9wLWNvbG9yPSIjNDUzMDVmIi8+PC9saW5lYXJHcmFkaWVudD48ZmlsdGVyIGlkPSJnbG93Ij48ZmVHYXVzc2lhbkJsdXIgc3RkRGV2aWF0aW9uPSI1Ii8+PC9maWx0ZXI+PHBhdHRlcm4gaWQ9InN0YXJzIiB3aWR0aD0iOTMiIGhlaWdodD0iNzciIHBhdHRlcm5Vbml0cz0idXNlclNwYWNlT25Vc2UiPjxjaXJjbGUgY3g9IjEzIiBjeT0iMjIiIHI9IjEuNSIgZmlsbD0iI2U5ZDlmZiIvPjxjaXJjbGUgY3g9IjY1IiBjeT0iNTkiIHI9IjEiIGZpbGw9IiNmY2U0YWUiLz48L3BhdHRlcm4+PC9kZWZzPjxyZWN0IHdpZHRoPSIxMDAwIiBoZWlnaHQ9IjUyMCIgZmlsbD0idXJsKCNza3kpIi8+PHJlY3Qgd2lkdGg9IjEwMDAiIGhlaWdodD0iNTIwIiBmaWxsPSJ1cmwoI3N0YXJzKSIvPjxnIGZpbGw9Im5vbmUiIHN0cm9rZT0iI2M5YTdlOSIgb3BhY2l0eT0iLjIzIj48ZWxsaXBzZSBjeD0iNTAwIiBjeT0iMjYwIiByeD0iMTAwIiByeT0iNDguMCIvPjxlbGxpcHNlIGN4PSI1MDAiIGN5PSIyNjAiIHJ4PSIxNjUiIHJ5PSI3OS4yIi8+PGVsbGlwc2UgY3g9IjUwMCIgY3k9IjI2MCIgcng9IjIzMCIgcnk9IjExMC4zOTk5OTk5OTk5OTk5OSIvPjxlbGxpcHNlIGN4PSI1MDAiIGN5PSIyNjAiIHJ4PSIyOTUiIHJ5PSIxNDEuNiIvPjxlbGxpcHNlIGN4PSI1MDAiIGN5PSIyNjAiIHJ4PSIzNjAiIHJ5PSIxNzIuNzk5OTk5OTk5OTk5OTgiLz48ZWxsaXBzZSBjeD0iNTAwIiBjeT0iMjYwIiByeD0iNDI1IiByeT0iMjA0LjAiLz48ZWxsaXBzZSBjeD0iNTAwIiBjeT0iMjYwIiByeD0iNDkwIiByeT0iMjM1LjIiLz48ZWxsaXBzZSBjeD0iNTAwIiBjeT0iMjYwIiByeD0iNTU1IiByeT0iMjY2LjQiLz48ZWxsaXBzZSBjeD0iNTAwIiBjeT0iMjYwIiByeD0iNjIwIiByeT0iMjk3LjU5OTk5OTk5OTk5OTk3Ii8+PC9nPjxnIGZpbGw9InVybCgjbGFuZCkiIHN0cm9rZT0iI2JmYTRkNyIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNMjUgMTcwTDY1IDExMCAxMzAgMTIwIDE3NyA2NSAyNjAgOTAgMzIwIDE0NSAzMDAgMjE4IDI0MiAyNDggMTU1IDI0MCA4MCAyNjUgMzAgMjIwWiIvPjxwYXRoIGQ9Ik0zNDAgMzM1TDM5MCAyNzUgNDcwIDI5MCA1MzAgMjQ1IDYxNSAyODAgNjc1IDM0MCA2MjUgNDIwIDU0MCA0NDUgNDU1IDQyNSAzNzUgNDUwIDMyMCAzOTBaIi8+PHBhdGggZD0iTTY4MCAxNjBMNzIwIDk1IDc5NSAxMTAgODUwIDUwIDkzMCAxMDAgOTgwIDE2NSA5NTUgMjQwIDg3NSAyNjAgNzkwIDIzMCA3MTAgMjU1WiIvPjwvZz48ZyBmaWxsPSJub25lIiBzdHJva2U9IiNlNWM0ZmYiIG9wYWNpdHk9Ii40MiIgc3Ryb2tlLXdpZHRoPSIyIj48cGF0aCBkPSJNNTAgMTk1TDEyMCAxNDUgMTcwIDE4NSAyNDAgMTIwIDI5MCAxODBNMzUwIDM4MEw0MjAgMzIwIDQ4MCAzNzAgNTUwIDMwMCA2NDAgMzYwTTcwMCAyMDBMNzcwIDEzNSA4MjAgMTgwIDg3MCAxMDAgOTUwIDE3NSIvPjwvZz48cGF0aCBkPSJNMTY1IDE5MCBDMjgwIDE5MCAzMzAgMzYwIDUwMCAzNjAgUzcwMCAxOTAgODM1IDE5MCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjZjhkOWEyIiBzdHJva2Utd2lkdGg9IjEyIiBvcGFjaXR5PSIuNjUiIGZpbHRlcj0idXJsKCNnbG93KSIvPjxwYXRoIGQ9Ik0xNjUgMTkwIEMyODAgMTkwIDMzMCAzNjAgNTAwIDM2MCBTNzAwIDE5MCA4MzUgMTkwIiBmaWxsPSJub25lIiBzdHJva2U9IiNmZmU3YjQiIHN0cm9rZS13aWR0aD0iMyIgc3Ryb2tlLWRhc2hhcnJheT0iMyAxMiIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIi8+PGcgZmlsbD0iI2Y5ZTNiNSIgb3BhY2l0eT0iLjciPjxwYXRoIGQ9Ik01MDAgMjVsOCAyNSAyNSA4LTI1IDgtOCAyNS04LTI1LTI1LTggMjUtOFoiLz48cGF0aCBkPSJNNTUgNDIwbDUgMTggMTggNS0xOCA1LTUgMTgtNS0xOC0xOC01IDE4LTVaIi8+PC9nPjwvc3ZnPg==") center/100% 100% no-repeat!important;padding:24px 16px 45px!important;min-height:490px; border:0!important;box-shadow:0 0 35px #b88aff44; border-radius:45% 45% 8% 8% / 5% 5% 5% 5%;}\n.st-key-dd_world_map [data-testid="stColumn"],.st-key-agent_cards [data-testid="stColumn"]{background:transparent!important;border:0!important;box-shadow:none!important;}\n.st-key-agent_cards [data-testid="stColumn"]:before,.st-key-agent_cards [data-testid="stColumn"]:after{display:none!important;}\n.dd-waypoint{text-align:center;color:#fff0d1!important;text-shadow:0 2px 5px #170d28;}\n.dd-waypoint img{width:105px;height:105px;object-fit:contain;filter:drop-shadow(0 0 14px #e0b6ff);animation:dd-map-float 3s ease-in-out infinite;}\n.dd-waypoint strong{display:block;font-size:1.18rem;color:#fff0d1!important;line-height:1.3;}\n.dd-waypoint small{color:#f5dcff!important;}\n.st-key-dd_world_map button{background:linear-gradient(110deg,#42265e,#76538f)!important;color:#fff4db!important;border:1px solid #e7c998!important;border-radius:40px!important;box-shadow:0 0 15px #d4a0ff66!important;min-height:44px!important;}\n.st-key-dd_world_map button p{color:#fff4db!important;}\n.st-key-dd_world_map button:hover{box-shadow:0 0 25px #f9dfa5!important;}\n.dd-map-summary{text-align:center;color:#f5dcb0!important;letter-spacing:.08em;padding:12px;}\n.dd-hud-item{background:transparent!important;border:0!important;box-shadow:none!important;}\n.st-key-battle_problem_card{background:transparent!important;border:0!important;box-shadow:none!important;}\n@keyframes dd-map-float{50%{transform:translateY(-7px);filter:drop-shadow(0 0 22px #f0d3ff);}}\n@media(max-width:640px){.st-key-dd_world_map{background-size:cover!important;}.dd-map-offset{height:0!important;}.dd-letter{padding:22px;}}\n@media(prefers-reduced-motion:reduce){.dd-waypoint img{animation:none;}}\n</style>', unsafe_allow_html=True)

def adventure_mail(key, sender, subject, body):
    # Native HTML disclosure, styled as an animated envelope, not a Streamlit expander.
    st.markdown(r"""<style>
    details.dd-post {border:0!important;background:none!important;box-shadow:none!important;padding:0!important;margin:12px auto 22px!important;text-align:center;overflow:visible!important;}
    details.dd-post > summary {display:block!important;list-style:none!important;cursor:pointer;background:none!important;border:0!important;box-shadow:none!important;width:fit-content;margin:auto;padding:12px 22px!important;}
    details.dd-post > summary::-webkit-details-marker {display:none!important;}
    details.dd-post > summary::marker {content:'';}
    details.dd-post > summary:focus-visible {outline:2px solid #f6dca5;outline-offset:5px;border-radius:20px;}
    .dd-post-envelope {display:block;width:138px;height:96px;margin:8px auto;position:relative;filter:drop-shadow(0 0 15px #c18aff);animation:dd-post-hover 3s ease-in-out infinite;}
    .dd-post-envelope svg {width:100%;height:100%;overflow:visible;}
    .dd-post.dd-post-companion {margin:0 auto 4px!important;}
    .dd-post-companion > summary {padding:4px 12px!important;}
    .dd-post-pair {display:flex;align-items:center;justify-content:center;gap:clamp(12px,4vw,42px);}
    .dd-post-agent {display:flex;flex-direction:column;align-items:center;justify-content:center;max-width:220px;}
    .dd-post-agent img {width:clamp(90px,15vw,150px);height:clamp(90px,15vw,150px);object-fit:contain;filter:drop-shadow(0 0 10px #b888ef88);animation:dd-agent-hover 3s ease-in-out infinite;}
    .dd-post-agent b {font-size:clamp(12px,1.7vw,18px);color:#ffe5b0!important;text-shadow:0 0 7px #a775d6;}
    .dd-post-mail-side {display:flex;flex-direction:column;align-items:center;min-width:0;}
    @keyframes dd-agent-hover {0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
    @media(max-width:480px){.dd-post-pair{gap:8px}.dd-post-companion .dd-post-envelope{width:100px;height:74px}.dd-post-agent img{width:88px;height:88px}}

    .dd-post-flap {transform-origin:70px 13px;transition:transform .5s ease;}
    .dd-post[open] .dd-post-flap {transform:scaleY(-.65);}
    .dd-post[open] .dd-post-envelope {animation:none;}
    .dd-post-star {animation:dd-post-twinkle 1.8s ease-in-out infinite alternate;transform-origin:center;}
    .dd-post-star:nth-child(2n) {animation-delay:.7s;}
    .dd-post-label {display:block;color:#ffe4ac!important;font-size:.78rem;letter-spacing:.18em;text-shadow:0 0 12px #d8a2ff;}
    .dd-post-subject {display:block;color:#f8eaff!important;font-size:1rem;margin-top:5px;}
    .dd-post-close,.dd-post[open] .dd-post-open {display:none;}
    .dd-post[open] .dd-post-close {display:block;}
    .dd-post .dd-letter {text-align:left;max-width:650px;margin:8px auto 18px!important;}
    .dd-post[open] .dd-letter {animation:dd-post-unfold .55s cubic-bezier(.2,.8,.2,1) both;transform-origin:top center;}
    .dd-post .dd-letter h3 {color:#42234f!important;text-shadow:none!important;}
    @keyframes dd-post-hover {0%,100%{transform:translateY(0) rotate(-3deg)}50%{transform:translateY(-9px) rotate(3deg)}}
    @keyframes dd-post-twinkle {from{opacity:.25}to{opacity:1}}
    @keyframes dd-post-unfold {from{opacity:0;transform:translateY(-25px) scale(.85,.15)}to{opacity:1;transform:translateY(0) scale(1)}}
    @media(prefers-reduced-motion:reduce){.dd-post *, .dd-post[open] .dd-letter{animation:none!important;transition:none!important;}}
    </style>""", unsafe_allow_html=True)
    envelope = """<svg viewBox="0 0 140 100" aria-hidden="true"><g fill="#ffe4ad"><path class="dd-post-star" d="M8 5l3 7 7 3-7 3-3 7-3-7-7-3 7-3Z"/><path class="dd-post-star" d="M130 1l3 8 8 3-8 3-3 8-3-8-8-3 8-3Z"/><path class="dd-post-star" d="M135 77l2 5 5 2-5 2-2 5-2-5-5-2 5-2Z"/></g><rect x="13" y="13" width="114" height="74" rx="7" fill="#6c478d" stroke="#f0d3a0" stroke-width="2"/><path d="M14 84L70 42 126 84" fill="#8863a6" stroke="#d7b67f"/><path class="dd-post-flap" d="M14 14H126L70 59Z" fill="#ac84c5" stroke="#f5dca8" stroke-width="1.5"/><circle cx="70" cy="56" r="14" fill="#743d83" stroke="#f8dba1" stroke-width="2"/><path d="M70 46l3 7 7 3-7 3-3 7-3-7-7-3 7-3Z" fill="#ffe3a5"/></svg>"""
    selected = st.session_state.agent
    companion = key in ("battle", "maze", "runes") and selected in AGENT_AVATARS
    portrait = (f'<span class="dd-post-agent"><img src="{AGENT_AVATARS[selected]}" alt="{escape(selected)}">'
                f'<b>{escape(selected)} is ready for battle</b></span>') if companion else ""
    css_class = "dd-post dd-post-companion" if companion else "dd-post"
    html = (f'<details class="{css_class}"><summary><span class="dd-post-pair">{portrait}<span class="dd-post-mail-side">'
            f'<span class="dd-post-envelope">{envelope}</span>'
            f'<span class="dd-post-label dd-post-open">NEW LETTER · OPEN</span>'
            f'<span class="dd-post-label dd-post-close">CLOSE LETTER</span>'
            f'<span class="dd-post-subject">{escape(subject)}</span></span></span></summary>'
            f'<article class="dd-letter"><small>CELESTIAL POST · {escape(sender)}</small>'
            f'<h3>{escape(subject)}</h3><p>Dear {escape(selected or "Defender")},</p>'
            f'<p>{escape(body)}</p><p><b>Sealed with starlight</b></p></article></details>')
    st.markdown(html, unsafe_allow_html=True)

REALM_LORE = {
    "Limits Realm": ("The Frostbound Isles", "The crystal bridges are fading. Solve the limits to restore their light.", "Follow the crystal corridors to the hidden portal.", "Recover the paired frost runes to restore the island's spark."),
    "Algebraic Derivatives Realm": ("The Ember Citadel", "An ancient forge has fallen silent. Use differentiation to rekindle its flames.", "Cross the winding fortress and find the ember gate.", "Unite the scattered forge runes to awaken its magic."),
    "Transcendental Functions Realm": ("The Astral Sanctuary", "The stars have lost their rhythm. Restore the celestial equations to guide them home.", "Navigate the star-forged passages to the celestial portal.", "Match the celestial runes and return the final light to the tower.")
}


def completion_letter(archive, title, message, next_message, sender, achievement):
    recipient = escape(st.session_state.agent or "Traveler")
    # Each completed trial has its own delivery state, reset on a new game.
    delivery_key = "magic_delivery_" + str(st.session_state.realm) + "_" + title
    opened = st.session_state.get(delivery_key, False)
    mode = "wand" if archive == "THE REALM GUARDIAN" or (archive == "THE RUNE ARCHIVE" and st.session_state.match_level == 2) else "bottle" if archive == "THE ENCHANTED GROVE" else "oracle"
    bottle = '<svg viewBox="0 0 240 220" aria-hidden="true"><defs><linearGradient id="glass"><stop stop-color="#c9eaff" stop-opacity=".65"/><stop offset=".5" stop-color="#a88bdc" stop-opacity=".2"/><stop offset="1" stop-color="#e8c4ff" stop-opacity=".7"/></linearGradient></defs><g class="magic-prop"><path d="M99 43H141V79Q180 98 180 151Q180 194 120 198Q60 194 60 151Q60 98 99 79Z" fill="url(#glass)" stroke="#e4d0ff" stroke-width="3"/><path d="M68 154Q120 132 172 154V169Q120 204 68 169Z" fill="#b780dc" opacity=".65"/><g class="magic-scroll"><rect x="105" y="91" width="30" height="76" rx="8" fill="#f5dbac" stroke="#ad8052" stroke-width="2"/><path d="M110 100H130M110 110H130M110 120H130" stroke="#986d53"/><rect x="103" y="124" width="34" height="8" fill="#92547c"/></g><rect class="magic-cork" x="96" y="28" width="48" height="22" rx="5" fill="#c49b70" stroke="#f5d9a1"/><path d="M78 130Q80 105 98 96" fill="none" stroke="white" stroke-opacity=".7" stroke-width="4" stroke-linecap="round"/></g></svg>'
    wand = '<svg viewBox="0 0 240 220" aria-hidden="true"><g class="magic-prop magic-wand"><path d="M65 180L169 65" stroke="#f2cc8d" stroke-width="12" stroke-linecap="round"/><path d="M65 180L109 131" stroke="#69446f" stroke-width="16" stroke-linecap="round"/><path d="M169 42L175 59L192 65L175 71L169 88L163 71L146 65L163 59Z" fill="#fff2bd" stroke="#e7b96d" stroke-width="2"/></g></svg>'
    oracle = f'<img class="magic-prop magic-oracle" src="{load_agent_portrait("Teller.png")}" alt="The Fortune Teller">' if mode == "oracle" else ""
    prop = {"wand": wand, "bottle": bottle, "oracle": oracle}[mode]
    particles = "".join(f'<i style="--x:{(i*37)%97}%;--y:{(i*23)%91}%;--d:{(i%9)*.17}s;--r:{3+i%6}px"></i>' for i in range(32))
    st.markdown(r"""<style>
    .magic-delivery{position:relative;isolation:isolate;text-align:center;max-width:620px;margin:20px auto 8px;min-height:270px;overflow:hidden;color:#fff0c7;}
    .magic-delivery h3{color:#fff0c7!important;text-shadow:0 0 18px #e7b7ff!important;font-size:clamp(20px,3vw,30px)!important;}
    .magic-stage{position:relative;width:240px;height:220px;margin:auto;filter:drop-shadow(0 0 18px #d3a0ff);}
    .magic-stage svg,.magic-oracle{width:100%;height:100%;object-fit:contain;}
    .magic-prop{animation:magic-float 3s ease-in-out infinite;transform-origin:center;}
    .magic-aura{position:absolute;inset:15% 8%;border-radius:50%;background:radial-gradient(ellipse,#ffe7a666, #c18aff33 35%,transparent 70%);animation:magic-pulse 2s infinite alternate;z-index:-1;}
    .magic-dust{position:absolute;inset:0;pointer-events:none;z-index:2;}
    .magic-dust i{position:absolute;left:var(--x);top:var(--y);width:var(--r);height:var(--r);background:#fff3c5;clip-path:polygon(50% 0,62% 38%,100% 50%,62% 62%,50% 100%,38% 62%,0 50%,38% 38%);filter:drop-shadow(0 0 5px #fff);animation:magic-twinkle 1.5s var(--d) infinite alternate;}
    .magic-delivery.revealed .magic-dust i{animation:magic-burst .9s var(--d) both;}
    .magic-delivery.revealed .magic-cork{animation:magic-pop .8s both;}
    .magic-delivery.revealed .magic-scroll{animation:magic-rise 1s .15s both;}
    .magic-delivery.revealed .magic-wand{animation:magic-cast 1s both;}
    .magic-delivery.revealed .magic-aura{animation:magic-flash 1.2s both;}
    .magic-delivery.revealed .magic-oracle{animation:magic-cast 1s both;}
    @keyframes magic-float{50%{transform:translateY(-10px) rotate(3deg)}}
    @keyframes magic-pulse{to{transform:scale(1.25);opacity:.5}}
    @keyframes magic-twinkle{from{opacity:.2;transform:scale(.5)}to{opacity:1;transform:scale(1.7)}}
    @keyframes magic-burst{0%{opacity:0;transform:scale(.2)}45%{opacity:1;transform:scale(3)}100%{opacity:.2;transform:translateY(-30px) scale(.5)}}
    @keyframes magic-pop{to{transform:translate(45px,-45px) rotate(20deg);opacity:0}}
    @keyframes magic-rise{to{transform:translateY(-100px);opacity:0}}
    @keyframes magic-cast{40%{transform:rotate(-18deg) scale(1.12)}75%{transform:rotate(8deg);filter:brightness(1.8)}100%{transform:none}}
    @keyframes magic-flash{50%{transform:scale(2);background:#fff0bb;opacity:.85}100%{opacity:0}}
    @media(prefers-reduced-motion:reduce){.magic-delivery *{animation:none!important;}}
    </style>""", unsafe_allow_html=True)
    st.markdown(f'<section class="magic-delivery {"revealed" if opened else "waiting"}"><h3>You received a letter from {escape(sender)}</h3><div class="magic-stage"><div class="magic-aura"></div>{prop}</div><div class="magic-dust">{particles}</div></section>', unsafe_allow_html=True)
    if not opened:
        if st.button("Reveal the enchanted letter", key=delivery_key + "_button", use_container_width=True):
            st.session_state[delivery_key] = True
            st.rerun()
        st.stop()
    st.markdown(r"""<style>
    .dd-trial-letter {position:relative;max-width:560px;margin:28px auto 18px;padding:40px 38px 32px;text-align:center;background:radial-gradient(ellipse at center,#fff2d5 15%,#e8d1a8 80%,#c6a578);color:#493048!important;border:7px double #94704f;outline:1px solid #e7c28d;box-shadow:0 12px 40px #170c28aa,0 0 30px #c69af477;animation:dd-letter-arrive .85s 1.05s ease-out both;}
    .dd-trial-letter:before {content:'';position:absolute;inset:10px;border:1px solid #a98561;pointer-events:none;}
    .dd-trial-letter h2 {font-family:Georgia,serif!important;color:#51344b!important;text-shadow:none!important;font-size:clamp(24px,4vw,36px)!important;margin:12px 0!important;}
    .dd-trial-letter p,.dd-trial-letter small,.dd-trial-letter b {color:#493048!important;text-shadow:none!important;font-family:Georgia,serif!important;line-height:1.65;}
    .dd-trial-letter p {font-size:18px!important;text-align:left;margin:14px 0;}
    .dd-trial-letter .dd-letter-seal {width:66px;height:66px;margin:0 auto;display:block;}
    .dd-trial-letter .dd-letter-sign {text-align:right;font-style:italic;}
    .dd-trial-letter .dd-letter-rule {height:1px;background:linear-gradient(90deg,transparent,#96704c,transparent);margin:16px 0;}
    .st-key-battle_letter button,.st-key-maze_letter button,.st-key-next_match_1 button,.st-key-next_match_2 button,.st-key-finish_match_trial button {display:block;margin:0 auto;background:linear-gradient(#fff0ce,#d6b480)!important;color:#493048!important;border:3px double #94704f!important;box-shadow:0 0 15px #e7c28d66!important;min-height:48px;font-family:Georgia,serif!important;}
    .st-key-battle_letter button p,.st-key-maze_letter button p,.st-key-next_match_1 button p,.st-key-next_match_2 button p,.st-key-finish_match_trial button p {color:#493048!important;text-shadow:none!important;}
    @keyframes dd-letter-arrive {from{opacity:0;transform:translateY(22px) scale(.96)}to{opacity:1;transform:none}}
    @media(max-width:520px){.dd-trial-letter{padding:28px 22px;}}
    @media(prefers-reduced-motion:reduce){.dd-trial-letter{animation:none}}
    </style>""", unsafe_allow_html=True)
    st.markdown(f'''<article class="dd-trial-letter"><svg class="dd-letter-seal" viewBox="0 0 80 80" aria-hidden="true"><circle cx="40" cy="40" r="36" fill="#704568" stroke="#b48a55" stroke-width="3"/><circle cx="40" cy="40" r="28" fill="none" stroke="#e8c58a"/><path d="M40 14L64 40 40 66 16 40Z M40 24L47 33 56 40 47 47 40 56 33 47 24 40 33 33Z" fill="none" stroke="#e8c58a" stroke-width="2"/></svg><small>{escape(archive)} &middot; OFFICIAL NOTICE</small><h2>{escape(title)}</h2><div class="dd-letter-rule"></div><p>Dear {recipient},</p><p>{escape(message)}</p><p>{escape(next_message)}</p><p class="dd-letter-sign">With the blessing of the stars,<br><b>{escape(sender)}</b></p><div class="dd-letter-rule"></div><small>{escape(achievement)}</small></article>''', unsafe_allow_html=True)

def build_mage_transition(original_uri, mage_uri):
    # Render the actual image transition into a single, non-looping animation.
    from PIL import Image, ImageOps, ImageEnhance
    import math
    def decode(uri):
        im = Image.open(BytesIO(base64.b64decode(uri.split(',', 1)[1]))).convert('RGBA')
        im = ImageOps.contain(im, (420, 420), Image.Resampling.LANCZOS)
        canvas = Image.new('RGBA', (440, 440))
        canvas.alpha_composite(im, ((440-im.width)//2, (440-im.height)//2))
        return canvas
    before, after = decode(original_uri), decode(mage_uri)
    frames = []
    for i in range(71):
        t = i / 10
        a = max(0, min(1, (t-3.1)/2.2))
        a = a*a*(3-2*a)
        # Blend premultiplied alpha to avoid dark edges on transparent artwork.
        frame = Image.blend(before.convert('RGBa'), after.convert('RGBa'), a).convert('RGBA')
        light = math.exp(-((t-4.2)/0.65)**2)
        white = Image.new('RGBA', frame.size, 'white')
        white.putalpha(frame.getchannel('A'))
        frame = Image.blend(frame, white, light*.75)
        # Reserve palette index 255 for transparency on every frame.
        rgb = frame.convert('RGB').quantize(colors=255)
        rgb.paste(255, mask=frame.getchannel('A').point(lambda x: 255 if x < 90 else 0))
        rgb.info['transparency'] = 255
        frames.append(rgb)
    out = BytesIO()
    frames[0].save(out, format='GIF', save_all=True, append_images=frames[1:], duration=[100]*70+[1000], transparency=255, disposal=2, optimize=False)
    return 'data:image/gif;base64,' + base64.b64encode(out.getvalue()).decode('ascii')


def mage_awakening():
    import streamlit.components.v1 as components
    name = st.session_state.agent
    portrait = AGENT_AVATARS[name]
    mage_portrait = load_agent_portrait(f"{name}_mage.png")
    if mage_portrait.startswith("data:image/svg+xml"):
        st.error(f"Missing mage artwork: {name}_mage.png. Check the filename and image folder.")
        return
    if portrait.startswith("data:image/svg+xml"):
        st.error(f"Missing original artwork: {name}.png")
        return
    transition = build_mage_transition(portrait, mage_portrait)
    color = {"Aether":"#9eeaff", "Lyra":"#e9b0ff", "Kael":"#ffd18a"}[name]
    stars = "".join(f'<i class="star" style="--x:{(i*37)%97}%;--y:{(i*23)%85}%;--d:{i%13*.27}s"></i>' for i in range(65))
    html = r"""<style>
    @import url('https://fonts.googleapis.com/css2?family=Great+Vibes&family=Cinzel:wght@500;700&display=swap');
    *{box-sizing:border-box}body{margin:0;color:#fff3d7;background:transparent;text-align:center;font-family:Georgia,serif}
    .scene{height:650px;position:relative;overflow:hidden;border-radius:24px;background:radial-gradient(ellipse at 50% 45%,#674680 0%,#211733 45%,#080b20 90%);animation:scene 1.5s both;isolation:isolate}
    .star{position:absolute;left:var(--x);top:var(--y);width:4px;height:4px;background:#fff5d2;border-radius:50%;box-shadow:0 0 10px 2px #ffe6ae;animation:twinkle 2.8s var(--d) infinite alternate}
    .circle{position:absolute;left:50%;top:45%;width:min(78vw,390px);aspect-ratio:1;border:2px solid #e9ce91;border-radius:50%;box-shadow:0 0 30px #e8b8ff88,inset 0 0 25px #e8b8ff66;animation:circle 18s linear infinite;opacity:.7}
    .circle svg{width:100%;height:100%}.beam{position:absolute;top:0;left:50%;width:180px;height:75%;transform:translateX(-50%);background:linear-gradient(90deg,transparent,#fff3c5aa,#fff, #fff3c5aa,transparent);filter:blur(13px);mix-blend-mode:screen;animation:beam 8s both}
    .hero{position:absolute;top:14%;left:50%;width:min(78%,350px);height:360px;object-fit:contain;animation:hero 7s both,hover 4s 7s ease-in-out infinite;filter:drop-shadow(0 0 24px COLOR)}
    .orb{position:absolute;left:50%;top:42%;width:24px;height:24px;border-radius:50%;background:#fff;box-shadow:0 0 12px 8px var(--c),0 0 50px 16px var(--c);animation:orb 5s 1s both;transform:translate(var(--x),var(--y))}
    .flash{position:absolute;inset:0;background:radial-gradient(circle,#fff9dd,transparent 65%);pointer-events:none;animation:flash 7s both}
    .intro{position:absolute;top:25px;width:100%;letter-spacing:4px;font:500 15px Cinzel,Georgia;animation:intro 5s both}
    .message{position:absolute;bottom:24px;left:5%;width:90%;animation:reveal 1.6s 6.5s both;text-shadow:0 2px 12px #160c25}
    h1{font:400 clamp(42px,8vw,76px)/1.1 'Great Vibes','Brush Script MT',cursive;margin:0;color:#ffe7af}h2{font:700 clamp(17px,3vw,25px) Cinzel,Georgia;letter-spacing:3px;margin:12px 0}p{font-size:17px;line-height:1.5;margin:5px auto;max-width:540px}
    @keyframes scene{from{opacity:0}to{opacity:1}}@keyframes twinkle{from{opacity:.15;transform:scale(.5)}to{opacity:1;transform:scale(1.4)}}@keyframes circle{from{transform:translate(-50%,-50%) rotate(0)}to{transform:translate(-50%,-50%) rotate(360deg)}}
    @keyframes hero{0%{opacity:0;transform:translate(-50%,40px) scale(.8);filter:brightness(.3)}25%{opacity:1;transform:translate(-50%,0) scale(.95);filter:brightness(.7)}65%{filter:brightness(1.7) drop-shadow(0 0 45px COLOR)}100%{opacity:1;transform:translate(-50%,-15px) scale(1);filter:drop-shadow(0 0 24px COLOR)}}@keyframes hover{0%,100%{transform:translate(-50%,-15px)}50%{transform:translate(-50%,-25px)}}
    @keyframes orb{0%{opacity:0;transform:translate(var(--x),var(--y)) scale(.2)}25%{opacity:1;transform:translate(var(--x),var(--y)) scale(1)}80%{opacity:1;transform:translate(0,0) scale(.8)}100%{opacity:0;transform:translate(0,0) scale(.1)}}@keyframes beam{0%,40%{opacity:0;clip-path:inset(0 0 100% 0)}65%{opacity:.8;clip-path:inset(0)}100%{opacity:.12;clip-path:inset(0)}}@keyframes flash{0%,65%,100%{opacity:0}78%{opacity:.85}}@keyframes intro{0%,100%{opacity:0}20%,65%{opacity:1}}@keyframes reveal{from{opacity:0;transform:translateY(15px)}to{opacity:1;transform:none}}
    @media(prefers-reduced-motion:reduce){*{animation:none!important}.orb,.flash,.intro{display:none}.hero{transform:translateX(-50%)}.circle{transform:translate(-50%,-50%)}.beam{opacity:.12}}

    .hero-stage{position:absolute;top:14%;left:50%;width:min(78%,350px);height:360px;transform:translateX(-50%);animation:ascend 7s ease-in-out both, mage-float 4s 7s ease-in-out infinite;z-index:2}
    .hero-stage .hero{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;transform:none;filter:drop-shadow(0 0 24px COLOR);will-change:opacity,filter;}
    .hero-stage .original-form{opacity:1;z-index:1;transition:opacity 1.2s ease,filter 1.2s ease;animation:none}
    .hero-stage .mage-form{opacity:0;z-index:2;transition:opacity 1.2s ease,filter 1.2s ease;animation:none}.hero-stage.transformed .original-form{opacity:0;filter:brightness(3) blur(5px)}.hero-stage.transformed .mage-form{opacity:1;filter:drop-shadow(0 0 30px COLOR)}
    .flash{z-index:3;animation:transform-light 7s ease-in-out both;mix-blend-mode:screen}
    .beam{z-index:1}.orb{z-index:2}.message{z-index:4}
    @keyframes ascend{0%{transform:translate(-50%,35px) scale(.86)}30%{transform:translate(-50%,0) scale(.96)}75%,100%{transform:translate(-50%,-15px) scale(1)}}
    @keyframes mage-float{0%,100%{transform:translate(-50%,-15px)}50%{transform:translate(-50%,-26px)}}
    @keyframes original-dissolve{0%{opacity:0;filter:brightness(.35)}22%,55%{opacity:1;filter:brightness(1) drop-shadow(0 0 20px COLOR)}70%{opacity:0;filter:brightness(3) blur(5px)}100%{opacity:0}}
    @keyframes mage-materialize{0%,55%{opacity:0;filter:brightness(3) blur(7px)}72%{opacity:1;filter:brightness(1.8) drop-shadow(0 0 45px COLOR)}100%{opacity:1;filter:brightness(1) drop-shadow(0 0 24px COLOR)}}
    @keyframes transform-light{0%,48%{opacity:0}63%{opacity:.94}78%,100%{opacity:0}}
    @media(prefers-reduced-motion:reduce){.hero-stage{animation:none;transform:translateX(-50%)}.hero-stage .original-form{display:block}.hero-stage.transformed .mage-form{opacity:1;transform:none}.flash{display:none}}
     .hero-stage .original-form{animation:hide-original .01s 7s forwards} @keyframes hide-original{to{opacity:0}} .hero-stage .final-mage{opacity:0;z-index:5;animation:final-mage 0.01s 7s forwards} @keyframes final-mage{to{opacity:1}} @media(prefers-reduced-motion:reduce){.hero-stage .final-mage{opacity:1}}
    </style><div class="scene">STARS<div class="intro">THE THREE REALMS UNITE</div><div class="circle"><svg viewBox="0 0 200 200"><g fill="none" stroke="#ffe2a5"><circle cx="100" cy="100" r="91" stroke-dasharray="2 5"/><circle cx="100" cy="100" r="77"/><path d="M100 10L178 145H22Z M100 190L22 55H178Z"/></g></svg></div><div class="beam"></div><div class="hero-stage"><img class="hero original-form" src="TRANSITION_IMAGE" alt="AGENT transforming into a mage"><img class="hero final-mage" src="FINAL_MAGE" alt="AGENT restored mage"></div><b class="orb" style="--x:-125px;--y:65px;--c:#a6eaff"></b><b class="orb" style="--x:125px;--y:65px;--c:#e6a5ff"></b><b class="orb" style="--x:0px;--y:-135px;--c:#ffcf80"></b><div class="flash"></div><div class="message"><h1>Magic Awakened</h1><h2>AGENT · ASCENDED MAGE</h2><p>The power of the three realms now flows within you.<br>Your powers have been restored. Rise, for you are now a Mage.</p></div></div>"""
    # Original magical transformation cue, embedded so no separate asset is required.
    # The global background player now supplies victory.mp3.

    components.html(html.replace("COLOR", color).replace("STARS", stars).replace("AGENT", escape(name)).replace("FINAL_MAGE", mage_portrait).replace("TRANSITION_IMAGE", transition), height=660)


def restart_adventure():
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.rerun()


if st.session_state.page == "game_over":
    import streamlit.components.v1 as components
    fallen = st.session_state.agent
    portrait = AGENT_AVATARS.get(fallen, AGENT_AVATARS["Aether"])
    particles = ''.join(f'<i style="--a:{i*15}deg;--delay:{(i%8)*.19}s"></i>' for i in range(24))
    scene = r'''<style>
    *{box-sizing:border-box}body{margin:0;color:#f5dfc4;font-family:Georgia,serif;background:transparent}
    .scene{position:relative;max-width:850px;margin:auto;text-align:center;overflow:hidden;background:radial-gradient(ellipse at 50% 30%,#633b7c66,transparent 65%)}
    .stage{height:340px;position:relative;overflow:hidden;isolation:isolate}
    .portal{position:absolute;left:50%;top:48%;width:220px;height:290px;border-radius:50%;background:radial-gradient(ellipse,#10091c 25%,#32174e 55%,#b67cf1 78%,#f2d4ff 85%,transparent 90%);box-shadow:0 0 45px #b67cf1,inset 0 0 28px #d6b4ff;animation:portal 6s ease-in-out both}
    .portal:after{content:'';position:absolute;inset:12px;border:2px dashed #f3d3ff;border-radius:50%;animation:spin 3s linear infinite}
    .agent{position:absolute;left:50%;top:48%;width:245px;height:285px;object-fit:contain;animation:vanish 5.4s ease-in-out both;z-index:2}
    .stage i{position:absolute;left:50%;top:48%;width:5px;height:5px;border-radius:50%;background:#f8dfff;box-shadow:0 0 12px 3px #d5a2ff;z-index:3;animation:drift 3s var(--delay) ease-out both}
    h1{font-size:clamp(30px,6vw,52px);font-weight:normal;letter-spacing:.18em;margin:0 0 18px;color:#ffe8c0;text-shadow:0 0 20px #c99af3;animation:reveal 1s 5.5s both}
    .letter{max-width:560px;margin:0 auto 12px;padding:24px 30px;background:linear-gradient(120deg,#e2c49b,#fff0d1,#dfbf98);color:#53354e;border:4px double #a57b55;box-shadow:0 0 24px #d6a6ed55;text-align:left;animation:reveal 1s 6.2s both}
    .letter h2{text-align:center;font-weight:normal;font-style:italic;margin:0 0 12px;font-size:25px}.letter p{font-size:17px;line-height:1.5;margin:10px 0}.signature{text-align:right;font-style:italic}
    @keyframes portal{0%{transform:translate(-50%,-50%) scale(.02);opacity:0}22%,72%{transform:translate(-50%,-50%) scale(1);opacity:1}100%{transform:translate(-50%,-50%) scale(.01);opacity:0}}
    @keyframes spin{to{transform:rotate(360deg)}}
    @keyframes vanish{0%,18%{transform:translate(-50%,-50%) scale(1);opacity:1;filter:drop-shadow(0 0 22px #e3b5ff)}45%{filter:grayscale(.5) brightness(.85);opacity:.85}100%{transform:translate(-50%,-55%) scale(.04);opacity:0;filter:grayscale(1) blur(8px)}}
    @keyframes drift{0%,20%{transform:rotate(var(--a)) translateX(25px);opacity:0}40%{opacity:1}100%{transform:rotate(var(--a)) translateX(155px);opacity:0}}
    @keyframes reveal{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
    @media(prefers-reduced-motion:reduce){.stage{display:none}h1,.letter{animation:none}}
    </style><div class="scene"><div class="stage" aria-hidden="true"><div class="portal"></div><img class="agent" src="PORTRAIT" alt="">PARTICLES</div><h1>GAME OVER</h1><div class="letter"><h2>A Fallen Immortal</h2><p>Dear Traveler,</p><p>Your magic has faded, and your immortality has been lost.</p><p>Return to the beginning, reclaim your powers, and rise once more as an immortal mage.</p><p class="signature">— The Sorcerer</p></div></div>'''
    st.markdown(r'''<style>.st-key-fallen_restart{animation:fallen-button 1s 7s both;max-width:560px;margin:auto}@keyframes fallen-button{from{opacity:0;visibility:hidden}to{opacity:1;visibility:visible}}@media(prefers-reduced-motion:reduce){.st-key-fallen_restart{animation:none}}</style>''', unsafe_allow_html=True)
    components.html(scene.replace("PORTRAIT", portrait).replace("PARTICLES", particles), height=690, scrolling=True)
    with st.container(key="fallen_restart"):
        if st.button("Begin Again", type="primary", use_container_width=True):
            restart_adventure()

elif st.session_state.page == "agent":
    st.markdown(
        '<div class="dd-calligraphy dd-calligraphy-section"><img src="{}" alt="Choose Your Agent"></div>'.format(ORNATE_HEADING_ART['Choose Your Agent']),
        unsafe_allow_html=True
    )


    st.markdown(
        """
        <div class="dd-agent-intro">
            Three legendary defenders await your command.
            Their ancient powers have been sealed, and only courage, wisdom,
            and mastery of the trials can guide them to the Magical Tower.
        </div>
        """,
        unsafe_allow_html=True
    )

    adventure_mail("prologue", "Keeper of the Magical Tower", "Prologue · The legend of fallen magic", "The Magical Tower has been swallowed by an ancient curse. Aether, Lyra and Kael have lost their legendary powers. Choose a defender, conquer the three realms, escape their mazes and restore their matching runes.")

    with st.container(key="agent_cards"):


        cols = st.columns(3)


        st.markdown(r"""
        <style>
        /* Keep the Power line clearly below the decorative inner frame line
           and above the ability description box. */
        .st-key-agent_cards .dd-agent-power {
            position: relative !important;
            z-index: 3 !important;
            display: block !important;
            box-sizing: border-box !important;
            width: 100% !important;
            margin: 20px 0 22px !important;
            padding: 8px 0 0 !important;
            text-align: left !important;
            line-height: 1.5 !important;
            white-space: normal !important;
            overflow-wrap: break-word !important;
            color: #f8efff !important;
            font-size: 18px !important;
        }
        .st-key-agent_cards .dd-agent-power strong {
            color: #ffe5ab !important;
            font-size: 18px !important;
            line-height: 1.5 !important;
        }
        .st-key-agent_cards [data-testid="stColumn"] .stAlert {
            position: relative !important;
            z-index: 2 !important;
            margin-top: 0 !important;
        }
        </style>
        """, unsafe_allow_html=True)

        for col, (name, agent) in zip(cols, AGENTS.items()):


            with col:


                st.markdown(
                    f'<div class="dd-avatar-wrap"><img class="dd-avatar" src="{AGENT_AVATARS[name]}" '
                    f'alt="Illustrated wizard portrait of {escape(name)}"></div>',
                    unsafe_allow_html=True
                )
                st.markdown(
                    f'<div class="dd-agent-name-art"><img src="{AGENT_NAME_ART[name]}" alt="{escape(name)}"></div>',
                    unsafe_allow_html=True
                )


                st.write(f"**{agent['title']}**")


                st.markdown(
                    f'<div class="dd-agent-power">Power: <strong>{escape(str(agent["power"]))}</strong></div>',
                    unsafe_allow_html=True
                )


                st.markdown(f'**{escape(agent["description"])}**')


                if st.button(


                    f"Select {name}",


                    key=f"select_{name}",


                    use_container_width=True


                ):


                    if st.session_state.agent != name:
                        st.session_state.ult_charges = 0
                        st.session_state.ult_protected = None
                        st.session_state.ult_blocked = []
                        st.session_state.ult_active = False
                    st.session_state.agent = name


                    change_page("realm")


# =====================================


# PAGE 2: REALM SELECTION


# =====================================


elif st.session_state.page == "realm":


    agent = AGENTS[st.session_state.agent]
    st.markdown(
        f'<div class="dd-chosen-agent"><img src="{AGENT_AVATARS[st.session_state.agent]}" '
        f'alt="Selected wizard"><div><strong>{escape(st.session_state.agent)}</strong>'
        f'<span>{escape(agent["title"])} — {escape(agent["power"])}</span></div></div>',
        unsafe_allow_html=True
    )


    st.markdown('<div class="dd-map-summary">✦ THE CELESTIAL ATLAS ✦</div>', unsafe_allow_html=True)
    adventure_mail("atlas", "Keeper of the Magical Tower", "A summons from the tower", "Three territories have lost their ancient magic. Choose any waypoint on the atlas, overcome its calculus trials, navigate its labyrinth and restore its runes. Each recovered word brings your sealed powers closer to awakening.")
    with st.container(key="dd_world_map"):
        st.markdown('<div class="dd-map-summary">THE THREE LOST TERRITORIES</div>', unsafe_allow_html=True)
        cols = st.columns(3)
        for i, (name, realm) in enumerate(REALMS.items()):
            with cols[i]:
                if i == 1:
                    st.markdown('<div class="dd-map-offset" style="height:135px"></div>', unsafe_allow_html=True)
                restored = name in st.session_state.collected_words
                status = "✦ Spark restored" if restored else "◇ Awaiting exploration"
                st.markdown(f'<div class="dd-waypoint"><img src="{REALM_PORTAL_ART[name]}" alt=""><strong>{escape(REALM_LORE[name][0])}</strong><strong>{escape(name)}</strong><small>{status}</small></div>', unsafe_allow_html=True)
                if st.button("Travel to waypoint", key=f"realm_{name}", disabled=restored, use_container_width=True):
                    st.session_state.realm = name
                    reset_challenge()
                    change_page("battle")
    st.markdown(f'<div class="dd-map-summary">{len(st.session_state.collected_words)} / 3 sparks restored · {st.session_state.score} XP · {escape(rank)}</div>', unsafe_allow_html=True)

    if st.button("Change Agent"):


        change_page("agent")


# =====================================


# PAGE 3: BATTLE


# =====================================


elif st.session_state.page == "battle":


    realm_name = st.session_state.realm


    realm = REALMS[realm_name]


    agent_name = st.session_state.agent


    agent = AGENTS[agent_name]


    adventure_mail("battle", "Realm Guardian", "Chapter I · The sealed equations", REALM_LORE[realm_name][1])
    questions = realm["questions"]


    index = st.session_state.question_index


    # Enchanted quest parchment — live battle statistics.
    progress = 100 * index / max(1, len(questions))
    st.markdown("""<style>
    .dd-quest {position:relative; isolation:isolate; margin:8px auto 18px; padding:12px 4px 8px; color:#4e285e; max-width:1100px;}
    .dd-quest .quest-paper {position:relative; padding:22px 6% 26px; background:radial-gradient(ellipse at 50% 40%,#fff0d9 0%,#ead0bd 68%,#b88b9f 100%); clip-path:polygon(0% 7%,4% 3%,8% 5%,13% 0%,19% 4%,25% 2%,31% 5%,37% 1%,43% 4%,49% 0%,55% 4%,62% 1%,68% 5%,74% 2%,80% 4%,86% 0%,92% 5%,98% 2%,100% 12%,98% 29%,100% 46%,98% 63%,100% 83%,97% 98%,91% 95%,85% 100%,79% 96%,73% 99%,67% 95%,61% 100%,55% 96%,49% 99%,43% 95%,37% 100%,31% 96%,25% 99%,19% 95%,13% 100%,7% 96%,1% 99%,2% 80%,0% 60%,2% 40%,0% 22%);}
    .dd-quest .quest-aura {filter:drop-shadow(0 0 12px #bd7ae899) drop-shadow(0 0 3px #ffdb9b);}
    .dd-quest .quest-top {display:flex;align-items:center;justify-content:center;gap:12px;color:#ffe5b0;font-size:clamp(14px,2vw,21px);text-shadow:0 0 8px #b888ef;margin-bottom:5px;}
    .dd-quest .quest-top img {width:66px;height:66px;object-fit:contain;filter:drop-shadow(0 0 7px #d4a1ff);animation:ddQuestFloat 3s ease-in-out infinite;}
    .dd-quest .quest-title {font-size:clamp(30px,5vw,52px);font-style:italic;font-weight:700;line-height:1.15;text-align:center;color:#633477;text-shadow:0 1px #fff5d5;margin:0 0 12px;}
    .dd-quest .quest-stats {display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;text-align:center;position:relative;}
    .dd-quest .quest-stat {padding:5px 2px;color:#633477;min-width:0;}
    .dd-quest .quest-stat + .quest-stat {border-left:1px solid #aa7895;}
    .dd-quest .quest-label {font-size:12px;letter-spacing:2px;text-transform:uppercase;color:#79506d;}
    .dd-quest .quest-value {font-size:clamp(20px,3vw,32px);font-weight:700;overflow-wrap:anywhere;}
    .dd-quest .quest-track {height:12px;border:1px solid #bd925d;border-radius:20px;background:#563260;margin:14px 2% 4px;box-shadow:0 0 8px #9c66c6;overflow:hidden;}
    .dd-quest .quest-fill {height:100%;background:linear-gradient(90deg,#a878e2,#f8d59d);box-shadow:0 0 10px #fff0b8;transition:width .3s ease;}
    .dd-quest .quest-rune {position:absolute;right:5%;top:10%;width:90px;opacity:.16;pointer-events:none;animation:ddQuestSpin 30s linear infinite;}
    .dd-quest .quest-seal {position:absolute;right:3%;top:62px;width:44px;height:44px;border-radius:50%;background:radial-gradient(circle,#9a548f,#54234e);border:2px solid #d5ad72;color:#ffe2a3;display:grid;place-items:center;font-size:26px;box-shadow:0 3px 8px #44264c;z-index:2;}
    .dd-quest .quest-spark {position:absolute;color:#ffe0a5;text-shadow:0 0 9px #d7a0ff;font-size:25px;animation:ddQuestFloat 3.5s ease-in-out infinite;pointer-events:none;z-index:2;}
    @keyframes ddQuestFloat {50%{transform:translateY(-5px)}} @keyframes ddQuestSpin {to{transform:rotate(360deg)}}
    @media(prefers-reduced-motion:reduce){.dd-quest *{animation:none!important;transition:none!important}}
    </style>""", unsafe_allow_html=True)
    st.markdown(f"""<div class="dd-quest">
    <span class="quest-spark" style="left:1%;top:55px">✧</span><span class="quest-spark" style="right:1%;bottom:5px;animation-delay:1s">✦</span>
    <div class="quest-aura"><div class="quest-paper">
    <svg class="quest-rune" viewBox="0 0 100 100" fill="none" stroke="#784b86"><circle cx="50" cy="50" r="46"/><circle cx="50" cy="50" r="37"/><path d="M50 5L89 73H11Z M50 95L11 27H89Z"/></svg>
    <div class="quest-title">{escape(realm_name)}</div>
    <div class="quest-stats"><div class="quest-stat"><div class="quest-label">Agent</div><div class="quest-value">{escape(agent_name)}</div></div><div class="quest-stat"><div class="quest-label">Arcane Score</div><div class="quest-value">{st.session_state.score}</div></div><div class="quest-stat"><div class="quest-label">Challenge</div><div class="quest-value">{index + 1}/{len(questions)}</div></div></div>
    <div class="quest-track" role="progressbar" aria-label="Challenges completed" aria-valuemin="0" aria-valuemax="100" aria-valuenow="{progress:.1f}"><div class="quest-fill" style="width:{progress:.2f}%"></div></div>
    </div></div><div class="quest-seal" aria-hidden="true">✧</div></div>""", unsafe_allow_html=True)

    question = questions[index]


    # =================================


    # SPECIAL ABILITY — ENERGY-PAID ULT


    # =================================


    ss = st.session_state
    problem_id = (realm_name, index)
    if ss.ult_protected != problem_id:
        ss.ult_protected = None
        ss.ult_blocked = []
    st.subheader(f"Special Ability: {agent['power']}")
    st.caption("Requires 100 XP, 75 HP and 75 EP. Costs 25 XP, 50 EP and 75% of current HP. " + agent["description"] + "")
    ready = ss.score >= 100 and ss.health >= 75 and ss.energy >= 75
    active = ss.ult_charges > 0 or ss.ult_protected == problem_id
    if active:
        st.success(f"Spell active — {ss.ult_charges} unused ability charges.")
    elif not ss.answered:
        st.caption(f"Recharge needed: {max(0,100-ss.score)} XP · {max(0,75-ss.health)} HP · {max(0,75-ss.energy)} EP")
        if st.button("ACTIVATE ULT — 50 EP", disabled=not ready, use_container_width=True):
            ss.energy -= 50
            ss.health -= round(ss.health * .75)
            ss.score = 75
            ss.ult_charges = 2
            ss.ult_active = True
            ss.ult_cast_pending = True
            st.rerun()
    if agent_name == "Lyra" and ss.ult_charges > 0 and not ss.answered and ss.ult_protected != problem_id:
        if st.button("Reveal Oracle Hint", key=f"oracle_hint_{index}"):
            ss.ult_charges -= 1
            ss.ult_protected = problem_id
            st.rerun()
    if agent_name == "Lyra" and ss.ult_protected == problem_id:
        st.info("Oracle hint: " + question["hint"])
    if ss.ult_cast_pending:
        ss.ult_cast_pending = False
        cast_ultimate(agent_name, agent['power'])
    if ss.ult_notice:
        st.info(ss.ult_notice)
        ss.ult_notice = ""

    # =================================


    # ANSWER SELECTION


    # =================================


    st.markdown(r"""
    <style>
    .st-key-dd_notebook {position:relative!important; isolation:isolate; padding:36px 32px 28px!important; margin:24px 0!important; border:8px solid #543453!important; border-radius:22px 18px 18px 22px!important; background:linear-gradient(90deg,#6d426e,#402640 49%,#704b79 51%,#543453)!important; box-shadow:0 0 28px #bc83ff66,0 12px 25px #10081e!important;}
    .st-key-dd_notebook:before {content:"";position:absolute;inset:8px;z-index:-1;border:2px solid #cba66d;border-radius:12px;pointer-events:none;}
    .st-key-dd_notebook [data-testid="stHorizontalBlock"] {gap:26px!important;align-items:stretch!important;}
    .st-key-dd_notebook [data-testid="stColumn"] {position:relative!important; background:repeating-linear-gradient(0deg,transparent 0 27px,#92749c20 28px 29px),repeating-linear-gradient(90deg,transparent 0 27px,#92749c16 28px 29px),linear-gradient(105deg,#dfc6b0,#f8e9d4 30%,#f0dfd8 85%,#c6a4b4)!important; padding:24px 20px!important; border:1px solid #b58d75!important;border-radius:5px 12px 12px 5px!important;box-shadow:inset 0 0 25px #9a6c7844,0 4px 0 #bca0a3,0 8px 0 #96778e!important;min-height:360px;}
    .st-key-dd_notebook [data-testid="stColumn"]:before,.st-key-dd_notebook [data-testid="stColumn"]:after {display:none!important;}
    .st-key-dd_notebook:after {content:"";position:absolute;left:50%;top:55px;bottom:65px;width:40px;transform:translateX(-50%);z-index:5;pointer-events:none;background:repeating-linear-gradient(to bottom,transparent 0 20px,#53384b 20px 23px,#d9b77e 23px 29px,#79536a 29px 33px,transparent 33px 66px);border-radius:15px;}
    .st-key-dd_notebook .dd-page-title {color:#59365f!important;text-align:center;font-size:1.5rem;font-weight:800;letter-spacing:.05em;text-shadow:none!important;border-bottom:1px solid #b3949e;padding-bottom:10px;}
    .st-key-dd_notebook .dd-page-note {color:#76546c!important;text-align:center;font-size:1rem;text-shadow:none!important;}
    .st-key-dd_notebook .katex,.st-key-dd_notebook .katex * {color:#42284e!important;text-shadow:none!important;}
    .st-key-dd_notebook [data-testid="stLatex"] {background:transparent!important;border:0!important;box-shadow:none!important;padding:22px 0!important;overflow-x:auto;}
    .st-key-dd_notebook button {background:transparent!important;border:0!important;border-bottom:1px dashed #a88a9c!important;border-radius:0!important;box-shadow:none!important;min-height:54px!important;color:#492c55!important;text-shadow:none!important;}
    .st-key-dd_notebook button p {color:#492c55!important;text-shadow:none!important;font-size:1.15rem!important;}
    .st-key-dd_notebook button:hover,.st-key-dd_notebook button[kind="primary"] {background:#c8a0e755!important;box-shadow:0 0 14px #a36ad488!important;border-bottom:2px solid #8654aa!important;}
    .st-key-dd_notebook .dd-rune-sketch {text-align:center;color:#986ca7!important;font-size:3.8rem;line-height:1.2;opacity:.8;text-shadow:0 0 12px #e8c4ff;}
    .st-key-dd_notebook .dd-bookmark {position:absolute;right:8px;top:0;background:#80518f;color:#fff0d8!important;padding:5px 10px 14px;clip-path:polygon(0 0,100% 0,100% 100%,50% 78%,0 100%);font-size:.75rem;}
    .st-key-dd_seal button {background:radial-gradient(circle at 40% 25%,#a95a9f,#66316f 75%)!important;border:2px solid #d9b77e!important;border-radius:40px!important;box-shadow:0 0 18px #c78aff88!important;}
    .st-key-dd_seal button p {color:#fff1d8!important;}
    @media(max-width:640px){.st-key-dd_notebook{padding:18px 10px!important;}.st-key-dd_notebook:after{display:none;}.st-key-dd_notebook [data-testid="stColumn"]{min-height:0;padding:18px 12px!important;}}
    .stApp .st-key-dd_notebook button[kind="primary"]{background:#482461!important;color:#fff8ed!important;}
    .stApp .st-key-dd_notebook button[kind="primary"] *{color:#fff8ed!important;-webkit-text-fill-color:#fff8ed!important;}
    </style>
    """, unsafe_allow_html=True)
    selection_key = f"dd_selected_{realm_name}_{index}"
    if selection_key not in st.session_state:
        st.session_state[selection_key] = None
    with st.container(key="dd_notebook"):
        left_page, right_page = st.columns(2)
        with left_page:
            st.markdown(f'<span class="dd-bookmark">{index+1:02d}</span><div class="dd-page-title">✦ The Arcane Equation ✦</div><div class="dd-page-note">Trial {index+1} of {len(questions)} · {escape(realm_name)}</div>', unsafe_allow_html=True)
            st.latex(question["question"])
            st.markdown('<div class="dd-rune-sketch">☾ ◇ ✧</div><div class="dd-page-note">Study the inscription. Restore the magic.</div>', unsafe_allow_html=True)
        with right_page:
            st.markdown('<div class="dd-page-title">✧ Record Your Answer ✧</div><div class="dd-page-note">Choose the correct inscription.</div>', unsafe_allow_html=True)
            for choice_index, choice_text in enumerate(question["choices"]):
                letter = chr(65 + choice_index)
                selected = st.session_state[selection_key] == choice_text
                if st.button(f"{letter}  ·  ${choice_text}$" + ("  — BLOCKED" if choice_text in ss.ult_blocked else "  ✓" if selected else ""), key=f"dd_answer_{index}_{choice_index}", type="primary" if selected else "secondary", disabled=st.session_state.answered or choice_text in ss.ult_blocked, use_container_width=True):
                    st.session_state[selection_key] = choice_text
                    st.rerun()
    if not st.session_state.answered:
        answer = st.session_state[selection_key]


        with st.container(key="dd_seal"):
            submitted = st.button("Submit Answer", type="primary", use_container_width=True)
        if submitted:
            if answer is None:


                st.warning("Please choose an answer.")


            elif answer == question["answer"]:


                points = 20 if agent_name == "Kael" and ss.ult_charges > 0 else 10
                if points == 20:
                    ss.ult_charges -= 1


                st.session_state.energy = min(100, st.session_state.energy + 15)


                st.session_state.energy_notice = "Correct answer! +15 EP"


                st.session_state.health = min(100, st.session_state.health + 10)


                st.session_state.health_notice = "Correct answer! +10 HP"


                st.session_state.score = min(100, st.session_state.score + points)


                st.session_state.correct_count += 1


                st.session_state.last_points = points


                st.session_state.last_correct = True


                st.session_state.answered = True
                ss.ult_protected = None
                ss.ult_blocked = []
                ss.ult_active = ss.ult_charges > 0
                queue_answer_sound("double" if points == 20 else "correct")

                st.rerun()


            else:


                if agent_name == "Aether" and ss.ult_charges > 0:
                    ss.ult_charges -= 1
                    ss.ult_protected = problem_id
                    if answer not in ss.ult_blocked:
                        ss.ult_blocked.append(answer)
                    ss[selection_key] = None
                    ss.ult_notice = "Spell shielded your answer! No mistake or penalty recorded. Choose another option."
                    queue_answer_sound("shield")
                else:
                    ss.attempts += 1
                    ss.wrong_count += 1
                    ss.score = max(0, ss.score - 10)
                    ss.energy = max(0, ss.energy - 5)
                    ss.health = max(0, ss.health - 10)
                    ss.energy_notice = "Incorrect answer! −5 EP"
                    ss.health_notice = "Incorrect answer! −10 HP"
                    ss.ult_notice = "Incorrect! Try again."
                    queue_answer_sound("wrong")
                    ss[selection_key] = None
                st.rerun()

    # =================================


    # CORRECT ANSWER / NEXT CHALLENGE


    # =================================


    else:


        final_problem = index + 1 == len(questions)
        if final_problem:
            completion_letter("THE REALM GUARDIAN", "The Trial of Wisdom Is Complete",
                f"Congratulations, Traveler! You have successfully solved all {len(questions)} problems in {realm_name}. Your wisdom has awakened a spark of your forgotten magic.",
                "The enchanted labyrinth awaits. Accept this letter to begin your next challenge.",
                "The Realm Guardian", f"ALL {len(questions)} PROBLEMS SOLVED")
        else:
            st.success("Correct! You defeated the enemy!")
            st.write(f"You earned {st.session_state.last_points} points!")
            sparkle_effect()
        if st.button("Accept and Enter the Maze" if final_problem else "Continue Adventure",
                     type="primary", key="battle_letter" if final_problem else "battle_continue", use_container_width=True):

            if index + 1 < len(questions):

                st.session_state.question_index += 1

                st.session_state.answered = False

                st.session_state.hint_visible = False

                st.session_state.last_correct = False

                st.rerun()

            else:


                # The realm is recorded as conquered, then the player must
                # finish a short maze before reaching the victory screen.
                st.session_state.maze_position = [1, 1]
                st.session_state.maze_moves = 0
                st.session_state.maze_completed = False
                st.session_state.match_level = 1
                st.session_state.match_cards = []
                st.session_state.match_flipped = []
                st.session_state.match_found = []
                st.session_state.match_moves = 0
                st.session_state.match_locked = False
                change_page("bonus_game")

    st.divider()

    if st.button("Return to Realm Selection"):

        change_page("realm")

# =====================================

# =====================================
# BONUS GAME: THE ENCHANTED MAZE
# =====================================

elif st.session_state.page == "bonus_game":

    realm_name = st.session_state.realm or "Limits Realm"
    adventure_mail("maze", "Realm Guardian", "Chapter II · Beyond the labyrinth", REALM_LORE[realm_name][2])
    maze = build_realm_maze(realm_name)
    maze_size = len(maze)
    # Choose three reachable corridor tiles, spaced along the maze traversal.
    queue = [(1, 1)]
    distances = {(1, 1): 0}
    for r, c in queue:
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
            nr, nc = r+dr, c+dc
            if 0 <= nr < maze_size and 0 <= nc < maze_size and maze[nr][nc] != "#" and (nr,nc) not in distances:
                distances[(nr,nc)] = distances[(r,c)] + 1
                queue.append((nr,nc))
    candidates = sorted((pos for pos in distances if maze[pos[0]][pos[1]] == "." and distances[pos] >= 2), key=lambda pos: (distances[pos], pos))
    orb_rng = random.Random("restoration-orbs-" + realm_name)
    orb_positions = set()
    for i in range(3):
        segment = candidates[i*len(candidates)//3:(i+1)*len(candidates)//3]
        if segment:
            orb_positions.add(orb_rng.choice(segment))
    collected_orbs = st.session_state.maze_orbs_collected.setdefault(realm_name, set())
    active_orbs = orb_positions - collected_orbs
    orb_effect = st.session_state.maze_orb_effect
    st.session_state.maze_orb_effect = False
    realm_styles = {
        "Limits Realm": {
            "title": "Crystal Labyrinth", "wall": "crystal", "path": "stone",
            "accent": "#e6b6d5", "surface": "#392344",
            "description": "Navigate the frozen crystal corridors."
        },
        "Algebraic Derivatives Realm": {
            "title": "Inferno Labyrinth", "wall": "brick", "path": "ember",
            "accent": "#e7c28d", "surface": "#50304f",
            "description": "Find your way through the blazing fortress."
        },
        "Transcendental Functions Realm": {
            "title": "Celestial Labyrinth", "wall": "shadow", "path": "astral",
            "accent": "#c4a5ff", "surface": "#30234e",
            "description": "Cross the star-forged passages to reach the portal."
        }
    }
    style = realm_styles.get(realm_name, realm_styles["Limits Realm"])

    if "maze_position" not in st.session_state or st.session_state.maze_position == [0, 0]:
        st.session_state.maze_position = [1, 1]

    row, col = st.session_state.maze_position
    impact = st.session_state.maze_impact

    realm_number = {"Limits Realm": 1, "Algebraic Derivatives Realm": 2, "Transcendental Functions Realm": 3}.get(realm_name, 1)
    woodland_names = {1: "Moonlit Willow Labyrinth", 2: "Emberwood Grove", 3: "Astralwood Sanctuary"}
    st.markdown(f"""<div class="wood-quest"><small>CHAPTER II · THE WOODLAND TRIAL</small><h2>{woodland_names[realm_number]}</h2><p>Follow the ancient woodland paths. Beyond the living hedges, a celestial gate awaits.</p><div class="wood-stats">✧ Steps: {st.session_state.maze_moves} &nbsp; · &nbsp; Grove: {maze_size} × {maze_size} &nbsp; · &nbsp; Realm: {realm_number}/3</div></div>""", unsafe_allow_html=True)
    st.markdown(r"""<style>
    .wood-quest{background:linear-gradient(110deg,#fff0d4,#e6b6d5);color:#442746!important;padding:18px 30px;text-align:center;clip-path:polygon(0 4%,8% 1%,15% 4%,24% 0,35% 3%,48% 0,60% 3%,75% 1%,88% 4%,100% 0,99% 45%,100% 95%,88% 98%,76% 95%,64% 100%,50% 96%,35% 99%,22% 96%,10% 100%,0 96%,1% 50%);}
    .wood-quest h2{color:#593568!important;margin:0!important;padding:0!important;font-family:'Cinzel Decorative',Georgia,serif!important;text-shadow:none!important;font-size:clamp(22px,3vw,38px)!important;}
    .wood-quest p,.wood-quest small,.wood-stats{color:#52365a!important;margin:4px 0;}
    .wood-map{max-width:760px;margin:auto;filter:drop-shadow(0 0 12px #e6b6d577);}
    .wood-map svg{width:100%;height:auto;display:block;}
    .wood-hero{filter:drop-shadow(0 0 4px #fff0d4);animation:woodHover 1.8s ease-in-out infinite;transform-box:fill-box;transform-origin:center;}
    .wood-portal{filter:drop-shadow(0 0 5px #e7c28d);animation:woodPulse 2s ease-in-out infinite;transform-box:fill-box;transform-origin:center;}
    @keyframes woodHover{50%{transform:translateY(-2px)}} @keyframes woodPulse{50%{opacity:.72;transform:scale(.9)}}
    .wood-guide{text-align:center;color:#f5deb2;padding:8px 0;font-family:Georgia,serif;}
    .wood-guide h3{color:#ffe4ae!important;text-shadow:0 0 12px #a77de4;font-family:Georgia,serif!important;}
    .st-key-maze_controls button,.st-key-maze_restart button{background:linear-gradient(145deg,#69458c,#302047)!important;color:#fff0cf!important;border:1px solid #d5b478!important;border-radius:22px!important;min-height:48px!important;box-shadow:0 0 9px #e6b6d566!important;}
    .st-key-maze_controls button p,.st-key-maze_restart button p{color:#fff0cf!important;font-size:1.05rem!important;}
    @media(prefers-reduced-motion:reduce){.wood-hero,.wood-portal{filter:drop-shadow(0 0 5px #e7c28d);animation:none}}
    </style>""",unsafe_allow_html=True)

    def woodland_map():
        tile=40
        size=maze_size*tile
        parts=[f'<div class="wood-map"><svg xmlns="http://www.w3.org/2000/svg" viewBox="-8 -8 {size+16} {size+16}" role="img" aria-label="Woodland maze, agent at row {row+1}, column {col+1}">', '<defs><linearGradient id="grass" x2="1" y2="1"><stop stop-color="#65456f"/><stop offset="1" stop-color="#392344"/></linearGradient><radialGradient id="tree"><stop stop-color="#a789bc"/><stop offset=".65" stop-color="#69458c"/><stop offset="1" stop-color="#392344"/></radialGradient><radialGradient id="gate"><stop stop-color="#fff3c8"/><stop offset=".4" stop-color="#b78aff"/><stop offset="1" stop-color="#58348d" stop-opacity=".1"/></radialGradient><pattern id="soil" width="23" height="19" patternUnits="userSpaceOnUse"><rect width="23" height="19" fill="#d5b9df"/><path d="M3 4l3 1m10 9l4 -1M8 16l2 -2" stroke="#9274a5" opacity=".4"/></pattern></defs>']
        parts.append(f'<rect x="-6" y="-6" width="{size+12}" height="{size+12}" rx="14" fill="#392344" stroke="#e7c28d" stroke-width="2"/><rect width="{size}" height="{size}" fill="url(#grass)"/>')
        rng=random.Random(719+realm_number)
        for r in range(maze_size):
            for c in range(maze_size):
                x,y=c*tile,r*tile
                if maze[r][c]!="#":
                    parts.append(f'<rect x="{x}" y="{y}" width="40" height="40" fill="url(#soil)"/>')
                    for dx,dy,dr,dc in [(0,0,-1,0),(0,37,1,0),(0,0,0,-1),(37,0,0,1)]:
                        nr,nc=r+dr,c+dc
                        if not (0<=nr<maze_size and 0<=nc<maze_size) or maze[nr][nc]=="#":
                            w,h=(40,3) if dr else (3,40)
                            parts.append(f'<rect x="{x+dx}" y="{y+dy}" width="{w}" height="{h}" fill="#b18ac2"/>')
                else:
                    parts.append(f'<g transform="translate({x} {y})"><ellipse cx="20" cy="29" rx="19" ry="10" fill="#291a37" opacity=".7"/><path d="M17 17L16 35 23 35 23 17Z" fill="#68455e"/><circle cx="20" cy="17" r="19" fill="url(#tree)"/><circle cx="11" cy="14" r="9" fill="url(#tree)"/><circle cx="26" cy="10" r="10" fill="url(#tree)"/><path d="M8 12q4 -5 8 -4" stroke="#e6b6d5" opacity=".45" fill="none"/></g>')
                    if rng.random()<.22:
                        parts.append(f'<g transform="translate({x+28} {y+31})"><path d="M0 0v7" stroke="#e9cdb5" stroke-width="3"/><path d="M-6 0Q0 -12 6 0Z" fill="#bd8be7" stroke="#e6c9ff" stroke-width=".7"/><circle cx="0" cy="-3" r="1" fill="#fff2d2"/></g>')
                if maze[r][c]=="S":
                    parts.append(f'<g transform="translate({x} {y})"><path d="M7 34V17Q20 0 33 17V34" fill="none" stroke="#704765" stroke-width="6"/><path d="M7 34V17Q20 0 33 17V34" fill="none" stroke="#e7c28d" stroke-width="2"/></g>')
                if maze[r][c]=="E":
                    parts.append(f'<g transform="translate({x} {y})"><g class="wood-portal"><ellipse cx="20" cy="20" rx="18" ry="19" fill="url(#gate)"/><ellipse cx="20" cy="20" rx="11" ry="16" fill="none" stroke="#ffe7ad" stroke-width="2"/><path d="M20 9l3 8 8 3-8 3-3 8-3-8-8-3 8-3Z" fill="#fff0bd"/></g></g>')
        parts.append('''<defs><radialGradient id="restorationOrb"><stop stop-color="#ffffff"/><stop offset=".35" stop-color="#d9ffcc"/><stop offset=".7" stop-color="#75e9c1"/><stop offset="1" stop-color="#4188bc"/></radialGradient></defs><style>.restoration-orb{transform-box:fill-box;transform-origin:center;animation:orbFloat 1.8s ease-in-out infinite;filter:drop-shadow(0 0 5px #aaffdf)}@keyframes orbFloat{50%{transform:translateY(-3px) scale(1.12)}}@media(prefers-reduced-motion:reduce){.restoration-orb{animation:none}}</style>''')
        for orb_r, orb_c in sorted(active_orbs):
            parts.append(f'<g transform="translate({orb_c*40+20} {orb_r*40+20})"><g class="restoration-orb"><circle r="15" fill="#9affdf" opacity=".22"/><circle r="10" fill="url(#restorationOrb)" stroke="#efffdd" stroke-width="1.4"/><path d="M0 -7L2 -2 7 0 2 2 0 7 -2 2 -7 0 -2 -2Z" fill="#fff"/><circle cx="-12" cy="-9" r="1.8" fill="#fff"/><circle cx="12" cy="8" r="1.4" fill="#fff"/></g></g>')
        avatar=AGENT_AVATARS.get(st.session_state.agent,AGENT_AVATARS["Aether"])
        parts.append(f'<ellipse cx="{col*40+20}" cy="{row*40+34}" rx="14" ry="5" fill="#f7d99a" opacity=".8"/><image class="wood-hero" href="{escape(avatar,quote=True)}" x="{col*40-3}" y="{row*40-10}" width="46" height="48" preserveAspectRatio="xMidYMid meet"/>')
        if orb_effect and not impact:
            cx, cy = col*40+20, row*40+20
            parts.append(f'''<g transform="translate({cx} {cy})" pointer-events="none"><circle r="8" fill="none" stroke="#d5fff0" stroke-width="3"><animate attributeName="r" from="8" to="65" dur=".65s" fill="freeze"/><animate attributeName="opacity" from="1" to="0" dur=".65s" fill="freeze"/></circle><circle r="25" fill="#d5fff0" opacity="0"><animate attributeName="opacity" values="0;.7;0" dur=".55s" fill="freeze"/></circle>''')
            for i in range(16):
                parts.append(f'<g transform="rotate({i*22.5})"><path d="M0 -5L1.5 -1.5 5 0 1.5 1.5 0 5 -1.5 1.5 -5 0 -1.5 -1.5Z" fill="#fff8ce"><animateTransform attributeName="transform" type="translate" from="5 0" to="55 0" dur=".7s" fill="freeze"/><animate attributeName="opacity" values="0;1;0" dur=".7s" fill="freeze"/></path></g>')
            parts.append('</g>')
        if impact:
            cx, cy = col*40+20, row*40+20
            parts.append(f'''<style>
            .wood-hero {{animation: vanish .65s ease forwards!important;}}
            @keyframes vanish {{0%{{opacity:1}} 35%{{opacity:1;filter:brightness(4)}} 100%{{opacity:0;transform:scale(.1)}}}}
            .blast-ring {{transform-box:fill-box;transform-origin:center;animation:ring .9s ease-out both}}
            .blast-core {{transform-box:fill-box;transform-origin:center;animation:core .8s ease-out both}}
            .blast-smoke {{transform-box:fill-box;transform-origin:center;animation:smoke 1.25s ease-out both}}
            @keyframes ring {{from{{opacity:1;transform:scale(.15)}}to{{opacity:0;transform:scale(3.8)}}}}
            @keyframes core {{0%{{opacity:0;transform:scale(.1)}}25%{{opacity:1;transform:scale(1.5)}}100%{{opacity:0;transform:scale(2.5)}}}}
            @keyframes smoke {{0%{{opacity:0;transform:scale(.2)}}35%{{opacity:.85}}100%{{opacity:0;transform:translateY(-25px) scale(2.2)}}}}
            </style><defs><radialGradient id="blastfire"><stop stop-color="#fffbd2"/><stop offset=".4" stop-color="#ffcc48"/><stop offset=".75" stop-color="#ff6325"/><stop offset="1" stop-color="#b52b65" stop-opacity="0"/></radialGradient></defs>
            <g transform="translate({cx} {cy})"><circle class="blast-ring" r="22" fill="none" stroke="#ffd17a" stroke-width="3"/><circle class="blast-core" r="36" fill="url(#blastfire)"/>''')
            for i in range(12):
                parts.append(f'<g transform="rotate({i*30})"><circle r="3" fill="#ffe6a0"><animate attributeName="cx" from="0" to="65" dur=".85s" fill="freeze"/><animate attributeName="opacity" from="1" to="0" dur=".85s" fill="freeze"/></circle></g>')
            parts.append('<g class="blast-smoke" fill="#625267"><circle cx="-12" cy="-5" r="13"/><circle cx="9" cy="-12" r="16"/><circle cx="14" cy="7" r="12"/></g></g>')
        return ''.join(parts)+ '</svg></div>'

    def move_player(dr, dc):
        current_r, current_c = st.session_state.maze_position
        next_r, next_c = current_r + dr, current_c + dc
        if (0 <= next_r < maze_size and 0 <= next_c < maze_size
                and maze[next_r][next_c] != "#"):
            st.session_state.maze_position = [next_r, next_c]
            st.session_state.maze_moves += 1
            if (next_r, next_c) in active_orbs:
                collected_orbs.add((next_r, next_c))
                for stat in ("score", "health", "energy"):
                    st.session_state[stat] = min(100, st.session_state[stat] + 5)
                st.session_state.maze_orb_effect = True
            if maze[next_r][next_c] == "E":
                st.session_state.maze_completed = True
        else:
            for stat in ("score", "health", "energy"):
                st.session_state[stat] = max(0, st.session_state[stat] - 10)
            st.session_state.maze_impact = True
            st.session_state.maze_fatal = any(st.session_state[k] <= 0 for k in ("score", "health", "energy"))

    if impact:
        import streamlit.components.v1 as components
        import wave, math, struct
        # Original synthesized arcade explosion; no external sound file required.
        audio = BytesIO()
        rng = random.Random(42)
        rate = 22050
        with wave.open(audio, "wb") as wav:
            wav.setparams((1, 2, rate, 0, "NONE", "not compressed"))
            low = 0.0
            samples = bytearray()
            for i in range(int(rate * .95)):
                t = i / rate
                low = .86 * low + .14 * rng.uniform(-1, 1)
                v = (.55 * math.sin(2*math.pi*(65*t-19*t*t)) + 1.5*low) * math.exp(-5*t) * min(1,t*300)
                samples.extend(struct.pack("<h", int(max(-1,min(1,v))*24000)))
            wav.writeframes(samples)
        sound = base64.b64encode(audio.getvalue()).decode("ascii")
        st.markdown(woodland_map(), unsafe_allow_html=True)
        components.html(f'<script>try{{const m=parent.__sortilegeMixer;if(m&&!m.muted){{const a=new parent.Audio("data:audio/wav;base64,{sound}");a.volume=.75;a.play().catch(()=>{{}});}}}}catch(e){{}}</script><div style="text-align:center;color:#ffcc9a;font:bold 23px Georgia">BOOM! &nbsp; −10 XP &nbsp; −10 HP &nbsp; −10 EP</div>', height=45)
        time.sleep(1.8)
        st.session_state.maze_position = [1, 1]
        st.session_state.maze_moves = 0
        st.session_state.maze_completed = False
        st.session_state.maze_impact = False
        if st.session_state.maze_fatal:
            st.session_state.page = "game_over"
        st.session_state.maze_fatal = False
        st.rerun()

    # Keep the maze as the main focus and place the movement pad beside it.
    game_board_col, game_controls_col = st.columns([3.4, 1.15], gap="large")

    with game_board_col:
        st.markdown(woodland_map(), unsafe_allow_html=True)
        if orb_effect:
            import streamlit.components.v1 as components
            import wave, math, struct
            audio = BytesIO()
            rate = 22050
            samples = bytearray()
            for i in range(int(rate * .72)):
                t = i / rate
                v = 0.0
                for j, freq in enumerate((880, 1174.66, 1567.98, 2093)):
                    u = t - j * .055
                    if u >= 0:
                        v += .19 * min(1, u*160) * math.exp(-7*u) * (math.sin(2*math.pi*freq*u) + .22*math.sin(2*math.pi*freq*2.01*u))
                samples.extend(struct.pack("<h", int(max(-1,min(1,v))*28000)))
            with wave.open(audio, "wb") as wav:
                wav.setparams((1, 2, rate, 0, "NONE", "not compressed"))
                wav.writeframes(samples)
            sound = base64.b64encode(audio.getvalue()).decode("ascii")
            components.html(f'<script>try{{const m=parent.__sortilegeMixer;if(m&&!m.muted){{const a=new parent.Audio("data:audio/wav;base64,{sound}");a.volume=.75;a.play().catch(()=>{{}});}}}}catch(e){{}}</script>', height=1)

        st.markdown('<div class="wood-guide">✧ Golden trail · Walkable path &nbsp; | &nbsp; Living trees · Walls &nbsp; | &nbsp; Violet gate · Exit</div>',unsafe_allow_html=True)

    with game_controls_col:
        st.markdown('<div class="wood-guide"><h3>✧ Compass of the Grove ✧</h3><p>Avoid the walls! Each collision costs 10 XP, 10 HP and 10 EP and sends you back to the start.</p></div>',unsafe_allow_html=True)

        if not st.session_state.maze_completed:
            st.caption("Choose a direction:")
            with st.container(key="maze_controls"):
                if st.button("↑ North", use_container_width=True, key="maze_up"):
                    move_player(-1, 0)
                    st.rerun()

                left_col, stay_col, right_col = st.columns(3, gap="small")
                with left_col:
                    if st.button("←", use_container_width=True, key="maze_left"):
                        move_player(0, -1)
                        st.rerun()
                with stay_col:
                    if st.button("Wait", use_container_width=True, key="maze_stay"):
                        st.rerun()
                with right_col:
                    if st.button("→", use_container_width=True, key="maze_right"):
                        move_player(0, 1)
                        st.rerun()

                if st.button("↓ South", use_container_width=True, key="maze_down"):
                    move_player(1, 0)
                    st.rerun()


            if st.button("Restart This Maze", use_container_width=True, key="maze_restart"):
                st.session_state.maze_position = [1, 1]
                st.session_state.maze_moves = 0
                st.session_state.maze_completed = False
                st.rerun()
    if st.session_state.maze_completed:
        completion_letter("THE ENCHANTED GROVE", "The Labyrinth Is Conquered",
            f"Congratulations, Traveler! You have successfully escaped the enchanted labyrinth in {st.session_state.maze_moves} moves. Your courage has awakened another spark of magic.",
            "The Fortune Teller awaits with three rune-matching trials. Accept this letter to enter her chamber.",
            "The Keeper of the Grove", "LABYRINTH SUCCESSFULLY COMPLETED")
        if st.button("Accept and Enter the Rune Trials", type="primary",
                     use_container_width=True, key="maze_letter"):
            st.session_state.match_level = 1
            st.session_state.match_cards = []
            st.session_state.match_flipped = []
            st.session_state.match_found = []
            st.session_state.match_moves = 0
            st.session_state.match_locked = False
            change_page("memory_match")


# THREE-STAGE ENCHANTED RUNE MEMORY MATCH
elif st.session_state.page == "memory_match":
    adventure_mail("runes", "Rune Archivist", "Chapter III · The forgotten runes", REALM_LORE[st.session_state.realm or "Limits Realm"][3])
    st.title("The Enchanted Rune Cards")
    st.markdown("The cards conceal matching pairs. Turn over two cards at a time and find every pair to restore the defender's fading magic.")

    # Load the same eight local pictures on every rerun.
    levels = {1: 2, 2: 4, 3: 8}
    pair_count = levels.get(st.session_state.match_level, 2)
    symbols = [f"Rune {number}" for number in range(1, 9)]
    card_art_urls = cached_card_images()
    if len(card_art_urls) < 8:
        st.error("Put at least 8 different card pictures in the cards folder beside app.py.")
        st.stop()
    if not st.session_state.match_cards:
        deck = symbols[:pair_count] * 2
        random.shuffle(deck)
        st.session_state.match_cards = deck
        st.session_state.match_flipped = []
        st.session_state.match_found = []
        st.session_state.match_moves = 0
    # Browser-side matching: no Streamlit rerun until a trial is complete.

    import streamlit.components.v1 as components
    import tempfile, hashlib
    chamber_html = '<!doctype html><html><head><meta charset="utf-8"><style>\n*{box-sizing:border-box}body{margin:0;color:#ffe9ba;font-family:Georgia,serif;background:transparent} .chamber{position:relative;overflow:hidden;padding:24px 16px 32px;background:radial-gradient(ellipse at 50% 30%,#7945a077,transparent 60%),linear-gradient(135deg,#21112c,#41205b,#1a102b);border-radius:48% 48% 5% 5% / 4% 4% 5% 5%;border-top:2px solid #d7ad73;text-align:center}.chamber:before,.chamber:after{content:\'\';position:absolute;top:0;width:12%;height:260px;background:repeating-linear-gradient(100deg,#33164c,#67398a 20%,#35184c 40%);border-bottom:3px solid #d5a86b;border-radius:0 0 90% 0;pointer-events:none}.chamber:before{left:0}.chamber:after{right:0;transform:scaleX(-1)}h1{font-size:clamp(24px,4vw,42px);text-shadow:0 0 18px #d7a2ff;margin:10px 0}.encounter{display:flex;align-items:center;justify-content:center;gap:18px;position:relative;z-index:1}.agent{width:clamp(65px,15vw,150px);height:160px;object-fit:contain;filter:drop-shadow(0 0 12px #c18aff)}.oracle{width:clamp(100px,25vw,240px);border-radius:50%;filter:drop-shadow(0 0 16px #bd79ff);animation:float 4s ease-in-out infinite}.speech{max-width:400px;background:linear-gradient(110deg,#f4e2c6,#dcb9df);color:#40234d;padding:20px;clip-path:polygon(0 3%,10% 0,20% 3%,35% 0,50% 3%,65% 0,80% 3%,100% 0,98% 50%,100% 98%,80% 95%,60% 100%,40% 96%,20% 100%,0 97%,2% 50%);font-size:17px;line-height:1.5}.orb{width:75px;height:75px;margin:8px auto;background:radial-gradient(circle at 35% 25%,white,#e8aaff 18%,#9753e5 48%,#39206d 80%);border:2px solid #ffe2a4;border-radius:50%;box-shadow:0 0 25px #d998ff,inset 0 0 15px white;animation:float 3s ease-in-out infinite;display:grid;place-items:center;font-size:36px}.stats{margin:14px auto;color:#ffe8b3;font-size:17px;letter-spacing:1px}.table{position:relative;padding:26px 12px;background:radial-gradient(ellipse,#733f9c88,#29143d 75%);border-radius:45% 45% 12% 12% / 8% 8% 8% 8%;border-top:2px solid #d9ad73;box-shadow:0 10px 0 #1a0c28,inset 0 0 40px #a45bce55}.table:before{content:\'✧\';position:absolute;inset:0;display:grid;place-items:center;font-size:250px;color:#e4bb7730;pointer-events:none}.grid{position:relative;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;max-width:780px;margin:auto}.card{appearance:none;border:0;background:none;padding:0;aspect-ratio: .70;perspective:900px;cursor:pointer;min-width:0;position:relative}.inner{position:absolute;inset:0;transform-style:preserve-3d;transition:transform 100ms ease-in-out}.card.up .inner{transform:rotateY(180deg)}.face{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden;border-radius:10px}.back{display:grid;place-items:center;background:radial-gradient(circle,#75449a,#301744);border:2px solid #e6c47d;box-shadow:0 0 13px #c27aff88,inset 0 0 0 5px #3d205c,inset 0 0 0 6px #c49b68}.back svg{width:80%;height:80%}.front{transform:rotateY(180deg);display:grid;place-items:center}.front img{width:100%;height:100%;object-fit:contain;filter:drop-shadow(0 0 10px #e1a4ff);animation:float 3s ease-in-out infinite}.matched .front img{filter:drop-shadow(0 0 13px #ffdf80) drop-shadow(0 0 5px #fff)}.card:focus-visible{outline:3px solid white;outline-offset:4px}.spark{width:5px;height:5px;background:#ffe3a5;box-shadow:0 0 10px #e9a3ff;clip-path:polygon(50% 0,65% 35%,100% 50%,65% 65%,50% 100%,35% 65%,0 50%,35% 35%);position:absolute;color:#ffe3a5;text-shadow:0 0 12px #e9a3ff;animation:float 3s ease-in-out infinite;pointer-events:none}.message{min-height:30px;margin:18px 0 0;font-size:18px} @keyframes float{50%{transform:translateY(-6px);opacity:.85}}@media(max-width:520px){.encounter{flex-wrap:wrap;gap:5px}.agent{height:90px}.oracle{width:110px}.speech{order:3;font-size:15px}.grid{gap:7px}.stats{font-size:14px}}@media(prefers-reduced-motion:reduce){.spark,.oracle,.orb,.front img{animation:none}}\n</style></head><body><main id="root"></main><script>\nconst send=(type,extra={})=>parent.postMessage({isStreamlitMessage:true,type,...extra},\'*\');let current=null;\nfunction height(){send(\'streamlit:setFrameHeight\',{height:Math.ceil(document.body.scrollHeight)+8})}new ResizeObserver(height).observe(document.body);\nfunction render(a){if(current===a.token)return;current=a.token;let root=document.getElementById(\'root\');root.innerHTML=`<section class="chamber"><h1>The Fortune Teller’s Chamber</h1><div class="encounter"><img class="agent" alt="Your agent"><div class="speech"><b>The Fortune Teller</b><br><i>Welcome, Traveler...</i><br>The stars have brought you here. Unite the twin runes to awaken your forgotten magic.</div><img class="oracle" alt="Fortune teller"></div><div class="orb"></div><div class="stats" aria-live="polite"></div><div class="table"><div class="grid"></div></div><div class="message" role="status">Choose two sealed runes.</div></section>`;root.querySelector(\'.agent\').src=a.agent;root.querySelector(\'.oracle\').src=a.oracle;let chamber=root.querySelector(\'.chamber\');for(let i=0;i<18;i++){let star=document.createElement(\'span\');star.className=\'spark\';star.textContent=i%2?\'✧\':\'✦\';star.style.cssText=`left:${(i*37+7)%97}%;top:${(i*53+9)%94}%;animation-delay:${i*.19}s`;chamber.append(star)}let grid=root.querySelector(\'.grid\'),stats=root.querySelector(\'.stats\'),msg=root.querySelector(\'.message\'),found=new Set(a.found),moves=a.moves,first=null,locked=false;let cards=[];function update(){stats.textContent=`Trial ${a.level} / 3  ·  Pairs ${found.size/2} / ${a.deck.length/2}  ·  Moves ${moves}`;}a.deck.forEach((symbol,i)=>{let c=document.createElement(\'button\');c.className=\'card\';c.setAttribute(\'aria-label\',`Reveal rune ${i+1}`);c.innerHTML=`<span class="inner"><span class="face back"><svg viewBox="0 0 100 140"><g fill="none" stroke="#e8c78b"><ellipse cx="50" cy="70" rx="36" ry="51"/><path d="M50 12L88 70 50 128 12 70Z"/><circle cx="50" cy="70" r="25"/></g><path d="M50 25L58 60 86 70 58 80 50 115 42 80 14 70 42 60Z" fill="#ffe2a0"/></svg></span><span class="face front"><img alt=""></span></span>`;c.querySelector(\'img\').src=a.art[symbol];if(found.has(i)){c.classList.add(\'up\',\'matched\');c.disabled=true}cards.push(c);grid.append(c);c.onclick=()=>{if(locked||found.has(i)||first===i)return;try{void 0}catch(e){};c.classList.add(\'up\');if(first===null){first=i;return}let j=first;first=null;locked=true;moves++;update();if(a.deck[j]===symbol){found.add(j);found.add(i);for(let k of [j,i]){cards[k].classList.add(\'matched\');cards[k].disabled=true}update();msg.textContent=\'The stars align! A rune pair is restored.\';locked=false;if(found.size===a.deck.length){locked=true;msg.textContent=\'Your destiny awakens. Trial complete!\';setTimeout(()=>send(\'streamlit:setComponentValue\',{value:{token:a.token,found:[...found],moves},dataType:\'json\'}),350)}}else{msg.textContent=\'The stars do not align. Try again.\';setTimeout(()=>{cards[j].classList.remove(\'up\');c.classList.remove(\'up\');setTimeout(()=>{locked=false},100)},350)}}});update();height()}\nwindow.addEventListener(\'message\',e=>{if(e.data.type===\'streamlit:render\')render(e.data.args)});send(\'streamlit:componentReady\',{apiVersion:1});height();</script></body></html>'
    component_dir = Path(tempfile.gettempdir()) / ("dd_oracle_" + hashlib.sha256(chamber_html.encode()).hexdigest()[:12])
    component_dir.mkdir(exist_ok=True)
    (component_dir / "index.html").write_text(chamber_html, encoding="utf-8")
    oracle_component = components.declare_component("dd_oracle_chamber", path=str(component_dir))
    oracle_art = load_agent_portrait("Teller.png")
    token = str(st.session_state.realm) + ":" + str(st.session_state.match_level) + ":" + "|".join(st.session_state.match_cards)
    if len(st.session_state.match_found) < len(st.session_state.match_cards):
        result = oracle_component(token=token, deck=st.session_state.match_cards,
            art=dict(zip(symbols, card_art_urls)), agent=AGENT_AVATARS[st.session_state.agent],
            oracle=oracle_art, level=st.session_state.match_level,
            found=st.session_state.match_found, moves=st.session_state.match_moves,
            key="oracle_" + token, default=None)
        if isinstance(result, dict) and result.get("token") == token and sorted(result.get("found", [])) == list(range(len(st.session_state.match_cards))):
            st.session_state.match_found = result["found"]
            st.session_state.match_moves = result["moves"]
            st.session_state.match_flipped = []
    if len(st.session_state.match_found) == len(st.session_state.match_cards):
        trial = st.session_state.match_level
        completion_letter("THE RUNE ARCHIVE", f"Trial {trial} Successfully Completed",
            f"Congratulations! You have successfully matched all {pair_count} rune pairs and restored a portion of your forgotten magic.",
            "The next trial awaits. Accept this letter to continue your journey." if trial < 3 else "All three card trials are complete. Accept this letter to restore the realm rune.",
            "The Fortune Teller", f"ALL {pair_count * 2} CARDS MATCHED")
        if st.session_state.match_level < 3:
            if st.button("Accept and Continue", type="primary", key=f"next_match_{st.session_state.match_level}"):
                st.session_state.match_level += 1
                st.session_state.match_cards = []
                st.session_state.match_flipped = []
                st.session_state.match_found = []
                st.session_state.match_moves = 0
                st.rerun()
        else:
            if st.button("Accept and Restore the Realm Rune", type="primary", key="finish_match_trial"):
                realm_name = st.session_state.realm or "Current Realm"
                if realm_name not in st.session_state.collected_words:
                    realm_order = list(REALMS.keys())
                    word_index = realm_order.index(realm_name)
                    st.session_state.collected_words[realm_name] = st.session_state.sentence_words[word_index]
                if realm_name not in st.session_state.completed:
                    st.session_state.completed.append(realm_name)
                change_page("victory")
    st.caption("The three trials contain 2 pairs, 4 pairs, and 8 pairs (4, 8, and 16 cards). Each pair uses the same illustrated picture.")

# FINAL CHALLENGE: THE THREE-WORD MYSTERY SENTENCE

elif st.session_state.page == "final_sentence":

    st.markdown(
        '<div class="dd-calligraphy dd-calligraphy-section">'
        '<img src="{}" alt="The Ultimate Defender"></div>'.format(
            ORNATE_HEADING_ART['The Ultimate Defender']
        ),
        unsafe_allow_html=True
    )
    st.title("The Three-Word Mystery Sentence")
    st.success("You have conquered all three realms! The final challenge is now unlocked.")

    realm_order = list(REALMS.keys())
    earned_words = [
        st.session_state.collected_words.get(name, "")
        for name in realm_order
    ]

    st.markdown("### Your three secret words")
    word_cols = st.columns(3)
    for col, realm_name, word in zip(word_cols, realm_order, earned_words):
        with col:
            st.markdown(f"**{realm_name}**")
            st.info(word if word else "Not yet earned")

    expected_sentence = " ".join(earned_words).strip()

    if st.session_state.game_finished:
        mage_awakening()
        st.markdown("""<style>
        .st-key-play_again {animation:play-reveal 1s 8s both;max-width:420px;margin:auto}
        .st-key-play_again button{background:#f8dfad!important;color:#392044!important;border:2px solid #fff0cf!important;box-shadow:0 0 22px #c6a0ef88!important;font-weight:700!important}
        @keyframes play-reveal{from{opacity:0;visibility:hidden;transform:translateY(10px)}to{opacity:1;visibility:visible;transform:none}}
        @media(prefers-reduced-motion:reduce){.st-key-play_again{animation:none}}
        </style>""", unsafe_allow_html=True)
        if st.button("PLAY AGAIN", key="play_again", use_container_width=True):
            restart_adventure()

    elif st.session_state.final_failed:
        st.error(
            "That is not the correct sentence. Your adventure must begin again!"
        )
        st.warning(
            "You cannot retry this final sentence challenge. "
            "Restart the entire game and conquer all three realms again."
        )
        if st.button(
            "Restart the Entire Game",
            type="primary",
            use_container_width=True,
            key="restart_after_sentence_failure"
        ):
            restart_adventure()

    else:
        st.write(
            "Arrange the three words in the correct order to form one complete "
            "sentence. The challenge appears only after all three realms are conquered."
        )
        sentence_attempt = st.text_input(
            "Type the complete sentence:",
            placeholder="Enter the three words in the correct order...",
            key="final_sentence_answer"
        )

        if st.button(
            "Submit Final Sentence",
            type="primary",
            use_container_width=True,
            key="submit_final_sentence"
        ):
            normalize = lambda value: " ".join(
                re.sub(r"[^a-zA-Z ]", "", value).lower().split()
            )
            if not sentence_attempt.strip():
                st.warning("Enter the three-word sentence before submitting.")
            elif all(earned_words) and normalize(sentence_attempt) == normalize(expected_sentence):
                st.session_state.game_finished = True
                st.rerun()
            else:
                st.session_state.final_failed = True
                st.rerun()


# PAGE 4: VICTORY
# =====================================

elif st.session_state.page == "victory":
    st.markdown("<style>\n.dd-ceremony{text-align:center;max-width:900px;margin:0 auto;color:#f9e6c5;position:relative}\n.dd-ceremony h2{font-family:'Palatino Linotype',Georgia,serif!important;font-style:italic;font-size:clamp(32px,5vw,54px)!important;color:#ffe5b0!important;text-shadow:0 0 15px #b78aee;margin:0!important;padding:0!important}\n.dd-ceremony .dd-kicker{letter-spacing:.24em;font-size:13px;color:#e1c0ff}.dd-ceremony .dd-story{font-family:Georgia,serif;font-style:italic;font-size:19px;line-height:1.5;margin:8px auto;max-width:650px;color:#f5e5f8}\n.dd-ceremony .dd-achievements{display:flex;justify-content:center;gap:48px;margin:12px auto 0}.dd-achievements strong{display:block;font: bold 30px Georgia;color:#ffe3a3;text-shadow:0 0 12px #ba86ed}.dd-achievements small{color:#e5c9fa;letter-spacing:.1em}\n@media(max-width:600px){.dd-ceremony .dd-achievements{gap:22px}}\n</style>", unsafe_allow_html=True)
    agent_name = escape(str(st.session_state.agent))
    realm_name = escape(str(st.session_state.realm))
    st.markdown(f"""<div class="dd-ceremony"><div class="dd-kicker">✦ THE CELESTIAL CHRONICLES ✦</div><h2>Realm Conquered</h2><div class="dd-story">The ancient seal has shattered, {agent_name}. Your courage has awakened the magic of {realm_name}.</div><div class="dd-achievements"><div><small>ARCANE SCORE</small><strong>{st.session_state.score}</strong></div><div><small>REALMS RESTORED</small><strong>{len(st.session_state.completed)} / 3</strong></div></div></div>""", unsafe_allow_html=True)
    if not realm_conversation(st.session_state.realm, st.session_state.agent):
        st.stop()
    st.markdown("""<style>[class*="owl" i], [id*="owl" i], img[src*="owl" i], img[alt*="owl" i], .dd-forest-prop, .dd-sigil, .dd-rune {display:none!important}</style>""", unsafe_allow_html=True)
    earned_word = st.session_state.collected_words.get(st.session_state.realm)
    if earned_word:
        if not envelope_reward(st.session_state.realm, earned_word):
            st.stop()
        st.markdown('<div class="dd-ceremony"><div class="dd-story">Guard this sacred inscription, Defender. Three forgotten words shall unlock the final spell.</div></div>', unsafe_allow_html=True)

    if len(st.session_state.collected_words) == 3:


        st.markdown(
        '<div class="dd-calligraphy dd-calligraphy-section"><img src="{}" alt="The Ultimate Defender"></div>'.format(ORNATE_HEADING_ART['The Ultimate Defender']),
        unsafe_allow_html=True
    )


        st.success(


            "You have conquered all three realms! "
            "The world of Calculus is saved!"


        )


    if st.button(


        "Enter the Final Mystery" if len(st.session_state.collected_words) == 3 else "Journey to Another Realm",


        type="primary"


    ):


        change_page("final_sentence" if len(st.session_state.collected_words) == 3 else "realm")


    if st.button("Begin a New Chronicle"):
        restart_adventure()
