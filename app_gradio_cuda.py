import gradio as gr
from pathlib import Path

MODEL_PATH = r"C:\Users\luisf\muscriptor-0.2.2\muscriptor-0.2.2\muscriptor-large.safetensors"

def transcribe(audio, instruments=None):
    """Transcreve áudio para MIDI usando muscriptor com CUDA"""
    if audio is None:
        return "Por favor, carregue um arquivo de áudio.", None
    
    output_path = str(Path(audio).with_suffix('.mid'))
    
    try:
        cmd = ['uvx', '--torch-backend', 'cu128', 'muscriptor', 'transcribe', audio, '-o', output_path]
        
        if instruments:
            instruments_clean = ','.join(instruments) if isinstance(instruments, list) else instruments
            if instruments_clean.strip():
                cmd.extend(['--instruments', instruments_clean.strip()])
        
        cmd.extend(['--model', MODEL_PATH])
        
        print(f"Executando: {' '.join(cmd)}")
        
        import subprocess
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0 and Path(output_path).exists():
            notes_count = len([e for e in "notes"])  # Placeholder
            return f"✅ Transcrição concluída!\n📝 Arquivo salvo em: {output_path}", output_path
        else:
            return f"❌ Erro ({result.returncode}):\n{result.stderr}\n\n{result.stdout}", None
            
    except Exception as e:
        import traceback
        return f"❌ Erro: {str(e)}\n{traceback.format_exc()}", None


def list_instruments():
    """Obtém lista de instrumentos disponíveis"""
    try:
        result = subprocess.run(['uvx', '--torch-backend', 'cu128', 'muscriptor', 'list-instruments'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            return [line.strip() for line in result.stdout.strip().split('\n') if line.strip()]
    except:
        pass
    return ["acoustic_piano", "drums"]


import subprocess
all_instruments = list_instruments()

with gr.Blocks(title="MuScriptor - Transcrição Musical") as demo:
    gr.Markdown("# 🎵 MuScriptor - Transcrição Musical")
    gr.Markdown(f"Modelo: **large** (RTX 3060 CUDA)")
    
    with gr.Row():
        with gr.Column():
            audio_input = gr.Audio(
                type="filepath",
                label="Carregue seu arquivo de áudio"
            )
            
            instruments_input = gr.Dropdown(
                choices=all_instruments,
                multiselect=True,
                label="Instrumentos (opcional)"
            )
            
            transcribe_btn = gr.Button("🚀 Transcrever com CUDA", variant="primary")
        
        with gr.Column():
            output_text = gr.Textbox(
                label="Resultado",
                lines=15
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
