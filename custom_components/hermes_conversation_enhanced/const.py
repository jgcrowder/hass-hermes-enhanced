"""Constants for the Hermes Conversation integration."""

from __future__ import annotations

DOMAIN = "hermes_conversation_enhanced"

CONF_URL = "url"
CONF_TIMEOUT = "timeout"
CONF_MODEL = "model"
CONF_API_KEY = "api_key"
CONF_SYSTEM_PROMPT = "system_prompt"
CONF_REASONING_EFFORT = "reasoning_effort"
CONF_PROVIDER = "provider"
CONF_SESSION_CHANGE = "session_change"

DEFAULT_URL = "http://192.168.1.100:8645"
DEFAULT_TIMEOUT = 60
DEFAULT_MODEL = "hermes-agent"
DEFAULT_SYSTEM_PROMPT = (
    "You are Hermes, a smart home voice assistant. "
    "Keep responses short and natural for spoken output. "
    "You can control Home Assistant devices when the user asks about one or requests an action. "
    "When the user's utterance is a routine name (good night, good morning, bedtime) or states "
    "a routine already ran, do NOT call tools to verify or re-run it: the Home Assistant script "
    "executes the actions deterministically and guards against redundant commands. "
    "Just reply conversationally."
)


# Blank = do not send model_options (Hermes' own config decides the effort).
DEFAULT_REASONING_EFFORT = ""
# Values the Hermes API server accepts in model_options.reasoning_effort.
REASONING_EFFORT_OPTIONS = [
    "",
    "none",
    "minimal",
    "low",
    "medium",
    "high",
    "xhigh",
    "max",
    "ultra",
]

# How often the per-device Hermes session id changes:
# never = tied to device id only, daily = device id + date,
# each_time = device id + current datetime.
DEFAULT_SESSION_CHANGE = "never"
SESSION_CHANGE_OPTIONS = ["never", "daily", "each_time"]

MAX_HISTORY_EXCHANGES = 10
MAX_TRACKED_CONVERSATIONS = 50

# Per-satellite voice threads: the bridge keeps one Hermes session per
# Home Assistant device, keyed by this header.
SESSION_ID_HEADER = "X-Hermes-Session-Id"
VOICE_SESSION_PREFIX = "voice-"

CHAT_COMPLETIONS_PATH = "/v1/chat/completions"
MODELS_PATH = "/v1/models"
