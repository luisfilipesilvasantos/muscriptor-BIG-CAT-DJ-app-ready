import gradio as gr
import subprocess
from pathlib import Path

MODEL_PATH = r"C:\Users\luisf\muscriptor-0.2.2\muscriptor-0.2.2\muscriptor-large.safetensors"

def transcribe(audio, instruments=None):
    """Transcreve áudio para MIDI usando muscriptor"""
    if audio is None:
        return "Por favor, carregue um arquivo de áudio.", None
    
    output_path = str(Path(audio).with_suffix('.mid'))
    
    cmd = ['uvx', 'muscriptor', 'transcribe', audio, '-o', output_path]
    cmd.extend(['--model', MODEL_PATH])
    
    if instruments:
        instruments_clean = ','.join(instruments) if isinstance(instruments, list) else instruments
        if instruments_clean.strip():
            cmd.extend(['--instruments', instruments_clean.strip()])
    
    print(f"Executando: {' '.join(cmd)}")
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=None)
        
        if result.returncode == 0 and Path(output_path).exists():
            return f"✅ Transcrição concluída!\n📝 Arquivo salvo em: {output_path}", output_path
        else:
            msg = f"❌ Erro ({result.returncode}):\n{result.stderr}\n\nSaída:\n{result.stdout}"
            return msg, None
    except FileNotFoundError:
        return "❌ Comando 'uvx' não encontrado.", None
    except Exception as e:
        return f"❌ Erro durante a transcrição: {str(e)}", None


def list_instruments():
    """Obtém lista de instrumentos disponíveis"""
    try:
        result = subprocess.run(['uvx', 'muscriptor', 'list-instruments'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            return [line.strip() for line in result.stdout.strip().split('\n') if line.strip()]
    except:
        pass
    return []


all_instruments = list_instruments()

with gr.Blocks(title="MuScriptor - Transcrição Musical") as demo:
    gr.Markdown("# 🎵 MuScriptor - Transcrição Musical")
    gr.Markdown(f"Modelo: **large** ({MODEL_PATH})")
    
    with gr.Row():
        with gr.Column():
            audio_input = gr.Audio(
                type="filepath",
                label="Carregue seu arquivo de áudio"
            )
            
            instruments_input = gr.Dropdown(
                choices=all_instruments if all_instruments else ["acoustic_piano", "drums"],
                multiselect=True,
                label="Instrumentos (opcional)"
            )
            
            transcribe_btn = gr.Button("🚀 Transcrever", variant="primary")
        
        with gr.Column():
            output_text = gr.Textbox(
                label="Resultado",
                lines=10
            )
            midi_output = gr.File(
                label="Baixar arquivo MIDI"
            )
    
    transcribe_btn.click(
        fn=transcribe,
        inputs=[audio_input, instruments_input],
        outputs=[output_text, midi_output]
    )

demo.launch(share=False)
