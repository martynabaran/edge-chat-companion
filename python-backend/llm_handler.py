# import logging
# from typing import Any, Dict, List, Optional
# from langchain.llms import LlamaCpp
# from langchain.callbacks.manager import CallbackManager
# from langchain.callbacks.streaming_stdout import StreamingStdOutCallbackHandler
# from langchain.prompts import PromptTemplate
# from langchain.schema.output_parser import StrOutputParser
# import pyttsx3

# class LLMHandler():
#     def __init__(self, model_file, prompt_template, enable_tts):
#         """ Load the LLM model of your choice
#          Args:
#             model_file (str): path to the model file
#             prompt_template (str): prompt template"""
#         self.model_file = model_file
#         self.prompt_template = prompt_template
#         self.callback_manager = CallbackManager([StreamingCallbackHandler(enable_tts)])
#         self.llm = LlamaCpp(
#             model_path=model_file,
#             temperature=0.1,
#             n_gpu_layers=0,
#             n_batch=256,
#             callback_manager=self.callback_manager,
#             verbose=True,
#         )
#         self.model_metadata = {
#             "model_name": getattr(self.llm, "model_name", "unknown"),
#             "architecture": getattr(self.llm, "architecture", "llama"),  # default z logów
#             "model_type": getattr(self.llm, "model_type", "unknown"),
#             "quantization_version": getattr(self.llm, "quantization_version", "unknown"),
#             "model_params": getattr(self.llm, "model_params", "unknown"),
#             "context_length": getattr(self.llm, "n_ctx", "unknown"),
#             "num_layers": getattr(self.llm, "n_layer", "unknown")
#         }

#     def prompt(self, user_input: str) -> dict:
#         import time
#         prompt_obj = PromptTemplate(template=self.prompt_template, input_variables=["question"])
#         chain = prompt_obj | self.llm | StrOutputParser()
        
#         start_time = time.time()
#         result = chain.invoke({"question": user_input}, config={})
#         end_time = time.time()
#         response_time = end_time - start_time
        
#         # model_metadata = {
#         #     "architecture": getattr(self.llm.model, "architecture", "unknown"),
#         #     "model_name": getattr(self.llm.model, "name", "unknown"),
#         #     "model_params": getattr(self.llm.model, "params", "unknown"),
#         #     "quantization_version": getattr(self.llm.model, "quantization_version", "unknown")
#         # }
        
#         return {
#             "text": result,
#             "metadata": self.model_metadata,
#             "response_time": response_time
#         }


# class StreamingCallbackHandler(StreamingStdOutCallbackHandler):
#     """ Callback handler for streaming """

#     def __init__(self, enable_tts) -> None:
#         super().__init__()
#         self.enable_tts = enable_tts

#     def on_llm_start(
#         self, serialized: Dict[str, Any], prompts: List[str], **kwargs: Any
#     ) -> None:
#         """Run when LLM starts running."""
#         logging.debug("DEBUG: LLM started")
#         self.output = ""
#         if self.enable_tts:
#             self.tts_engine = pyttsx3.init()

#     def on_llm_end(self, response: Any, **kwargs: Any) -> None:
#         """Run when LLM ends running."""
#         logging.debug("DEBUG: LLM ended")
#         if self.enable_tts:
#             self.tts_engine.say(self.output)
#             self.tts_engine.runAndWait()

#     def on_llm_new_token(self, token: str, **kwargs: Any) -> None:
#         """Run on new LLM token. Only available when streaming is enabled."""
#         print(f"{token}", end="")
#         self.output += token

import logging
import re
import os
import time
from typing import Any, Dict, List
from langchain.llms import LlamaCpp
from langchain.callbacks.manager import CallbackManager
from langchain.callbacks.streaming_stdout import StreamingStdOutCallbackHandler
from langchain.prompts import PromptTemplate
from langchain.schema.output_parser import StrOutputParser
import pyttsx3

# def parse_gguf_filename(path):
#     filename = os.path.basename(path)  # np. tinyllama-1.1b-chat-v1.0.Q2_K.gguf
#     name, quant, fmt = filename.split(".")  # ["tinyllama-1.1b-chat-v1.0", "Q2_K", "gguf"]

#     # wydzielanie architektury, parametrów, typu i wersji
#     match = re.match(r"(.+)-(\d+(\.\d+)?[bBmM])-(.+)-v(\d+\.\d+)", name)

#     if not match:
#         return {
#             "architecture": None,
#             "params": None,
#             "type": None,
#             "version": None,
#             "quantization": quant,
#             "format": fmt
#         }

#     architecture, params, _, model_type, version = match.groups()

#     return {
#         "architecture": architecture,
#         "params": params,
#         "type": model_type,
#         "version": version,
#         "quantization": quant,
#         "format": fmt
#     }
# def parse_gguf_filename(filename: str) -> Dict[str, str]:
#     """
#     Parse GGUF model filename and extract metadata.
#     Example filename:
#         tinyllama-1.1b-chat-v1.0.Q2_K.gguf
#     """
#     name = filename.replace(".gguf", "")

#     # Regex dopasowujący najczęstsze nazwy modeli GGUF
#     pattern = r"(.+?)-(\d+\.?\d*)([bBmM])-(.+?)-(v\d+\.\d+)\.(Q.+)"
#     match = re.match(pattern, name)

#     if not match:
#         # fallback – nazwa jest niestandardowa
#         return {
#             "model_base_name": filename,
#             "params": "unknown",
#             "model_type": "unknown",
#             "version": "unknown",
#             "quantization": "unknown",
#         }

#     base_name, size, size_unit, model_type, version, quant = match.groups()

#     return {
#         "model_base_name": base_name,
#         "params": f"{size}{size_unit.upper()}",   # np. "1.1B"
#         "model_type": model_type,
#         "version": version,
#         "quantization": quant
#     }


# class LLMHandler():
#     def __init__(self, model_file, prompt_template, enable_tts):
#         """
#         Load the LLM model.
#         """
#         self.model_file = model_file
#         self.prompt_template = prompt_template
#         self.callback_manager = CallbackManager([StreamingCallbackHandler(enable_tts)])

#         # Load model
#         self.llm = LlamaCpp(
#             model_path=model_file,
#             temperature=0.1,
#             n_gpu_layers=0,
#             n_batch=256,
#             callback_manager=self.callback_manager,
#             verbose=True,
#         )

#         # Extract metadata from filename
#         filename_metadata = parse_gguf_filename(model_file.split("/")[-1])

#         # Full metadata exposed to UI
#         self.model_metadata = {
#             "model_file": model_file,
#             "architecture": "llama",  # always true for LlamaCpp
#             "context_length": getattr(self.llm, "n_ctx", "unknown"),
#             "num_layers": getattr(self.llm, "n_layer", "unknown"),

#             # Parsed metadata
#             **filename_metadata
#         }

#     def prompt(self, user_input: str) -> Dict[str, Any]:
#         """
#         Run inference and return:
#         - text response
#         - metadata about model
#         - response time
#         """
#         prompt_obj = PromptTemplate(template=self.prompt_template, input_variables=["question"])
#         chain = prompt_obj | self.llm | StrOutputParser()

#         start_time = time.time()
#         result = chain.invoke({"question": user_input}, config={})
#         end_time = time.time()

#         return {
#             "text": result,
#             "metadata": self.model_metadata,
#             "response_time": end_time - start_time
#         }
def parse_gguf_filename(path_or_filename: str) -> Dict[str, str]:
    """
    Robust parser for GGUF filenames that extracts:
      - model_name (base name, may include hyphens like 'llama-2')
      - params (e.g. '7b' or '1.1b')
      - model_type (e.g. 'chat')
      - version (e.g. 'v1.0' or None)
      - quantization (e.g. 'Q2_K')
      - format (e.g. 'gguf')
    Works with:
      ./models/llama-2-7b-chat.Q2_K.gguf
      ./models/tinyllama-1.1b-chat-v1.0.Q2_K.gguf
    """
    filename = os.path.basename(path_or_filename)

    # split off trailing .format (gguf) and quantization (Q...)
    # e.g. "tinyllama-1.1b-chat-v1.0.Q2_K.gguf" -> base="tinyllama-1.1b-chat-v1.0", quant="Q2_K", fmt="gguf"
    parts = filename.rsplit(".", 2)
    if len(parts) == 3:
        base, quant, fmt = parts
    elif len(parts) == 2:
        base, fmt = parts
        quant = None
    else:
        base = parts[0]
        quant = None
        fmt = None

    # split base by '-' to inspect components
    comps = base.split("-")

    # find params token (e.g. 1.1b, 7b, 13b, 125m)
    params_idx = None
    params_pattern = re.compile(r"^\d+(\.\d+)?[bBmM]$")
    for i, c in enumerate(comps):
        if params_pattern.match(c):
            params_idx = i
            break

    # determine version (optional, starts with 'v' followed by digits, e.g. v1.0)
    version = None
    if comps and re.match(r"^v\d+(\.\d+)*$", comps[-1]):
        version = comps[-1]
        possible_type_idx = len(comps) - 2
    else:
        possible_type_idx = len(comps) - 1

    # determine model_type (chat/instruct/etc.) if present
    model_type = None
    if possible_type_idx >= 0:
        model_type = comps[possible_type_idx]

    # model_name: everything before params_idx (if found), otherwise join up to model_type
    if params_idx is not None:
        model_name = "-".join(comps[:params_idx])
        params = comps[params_idx]
    else:
        # if no explicit params token, try to heuristically extract trailing 'b' or 'm' within tokens
        # fallback: try to find token containing 'b' or 'm'
        params = None
        for c in comps:
            if re.search(r"[bBmM]$", c):
                params = c
                break
        if params:
            idx = comps.index(params)
            model_name = "-".join(comps[:idx])
        else:
            # no params found: model_name is everything except final model_type/version
            end_idx = possible_type_idx
            model_name = "-".join(comps[:end_idx]) if end_idx > 0 else comps[0]

    # clean up values
    model_name = model_name or base
    params = params or "unknown"
    model_type = model_type or "unknown"
    quant = quant or "unknown"
    fmt = fmt or "unknown"

    return {
        "model_file_name": filename,
        "model_name": model_name,
        "params": params,
        "model_type": model_type,
        "version": version or "unknown",
        "quantization": quant,
        "format": fmt
    }


class LLMHandler():
    def __init__(self, model_file, prompt_template, enable_tts=False):
        """
        Load the LLM model.
        """
        self.model_file = model_file
        self.prompt_template = prompt_template
        self.callback_manager = CallbackManager([StreamingCallbackHandler(enable_tts)])

        # Load model
        self.llm = LlamaCpp(
            model_path=model_file,
            temperature=0.1,
            n_gpu_layers=0,
            n_batch=256,
            callback_manager=self.callback_manager,
            verbose=True,
        )

        # Extract metadata from filename (work with full path or just filename)
        filename_metadata = parse_gguf_filename(model_file.split("/")[-1])

        # Full metadata exposed to UI (keys consistent and predictable)
        self.model_metadata = {
            "model_file": model_file,
            "model_file_name": filename_metadata.get("model_file_name"),
            "model_name": filename_metadata.get("model_name"),
            "params": filename_metadata.get("params"),
            "model_type": filename_metadata.get("model_type"),
            "version": filename_metadata.get("version"),
            "quantization": filename_metadata.get("quantization"),
            "format": filename_metadata.get("format"),
            "architecture": "llama",  # LlamaCpp-backed models are 'llama' family
            "context_length": getattr(self.llm, "n_ctx", getattr(self.llm, "context_length", "unknown")),
            "num_layers": getattr(self.llm, "n_layer", "unknown")
        }

    def prompt(self, user_input: str) -> Dict[str, Any]:
        """
        Run inference and return:
        - text response
        - metadata about model
        - response time
        """
        prompt_obj = PromptTemplate(template=self.prompt_template, input_variables=["question"])
        chain = prompt_obj | self.llm | StrOutputParser()

        start_time = time.time()
        result = chain.invoke({"question": user_input}, config={})
        end_time = time.time()

        return {
            "text": result,
            "metadata": self.model_metadata,
            "response_time": end_time - start_time
        }

class StreamingCallbackHandler(StreamingStdOutCallbackHandler):
    """ Streaming token-by-token callback """

    def __init__(self, enable_tts) -> None:
        super().__init__()
        self.enable_tts = enable_tts

    def on_llm_start(self, serialized: Dict[str, Any], prompts: List[str], **kwargs: Any) -> None:
        logging.debug("DEBUG: LLM started")
        self.output = ""
        if self.enable_tts:
            self.tts_engine = pyttsx3.init()

    def on_llm_end(self, response: Any, **kwargs: Any) -> None:
        logging.debug("DEBUG: LLM ended")
        if self.enable_tts:
            self.tts_engine.say(self.output)
            self.tts_engine.runAndWait()

    def on_llm_new_token(self, token: str, **kwargs: Any) -> None:
        print(f"{token}", end="")
        self.output += token
