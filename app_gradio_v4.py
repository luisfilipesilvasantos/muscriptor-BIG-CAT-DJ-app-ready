import gradio as gr
from pathlib import Path

MODEL_PATH = r"C:\Users\luisf\muscriptor-0.2.2\muscriptor-0.2.2\muscriptor-large.safetensors"

def transcribe(audio, instruments=None):
    """Transcreve áudio para MIDI usando muscriptor com CUDA"""
    if audio is None:
        return "Por favor, carregue um arquivo de áudio.", None
    
    output_path = str(Path(audio).with_suffix('.mid'))
    
    try:
        print("Carregando modelo (com CUDA)...")
        # Usar uvx para garantir backend CUDA
        import subprocess
        
        cmd = ['uvx', '--torch-backend', 'cu128', 'muscriptor', 'transcribe', audio, '-o', output_path]
        if instruments:
            instruments_clean = ','.join(instruments) if isinstance(instruments, list) else instruments
            if instruments_clean.strip():
                cmd.extend(['--instruments', instruments_clean.strip()])
        
        cmd.extend(['--model', MODEL_PATH])
        
        print(f"Executando: {' '.join(cmd)}")
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode != 0:
            return f"❌ Erro ({result.returncode}):\n{result.stderr}", None
        
        if not Path(output_path).exists():
            return "❌ Arquivo MIDI não foi criado.", None
        
        print(f"Transcrevendo {audio}...")
        events = list(model.transcribe(audio))
        
        if not events:
            return "❌ Erro: Nenhum evento foi gerado.", None
        
        midi_bytes = model.transcribe_to_midi(audio)
        Path(output_path).write_bytes(midi_bytes)
        
        notes = [e for e in events if 'NoteStart' in str(type(e))]
        return f"✅ Transcrição concluída!\n📝 Arquivo salvo em: {output_path}\n🎵 Notas detectadas: {len(notes)}", output_path
        
    except FileNotFoundError:
        return "❌ Comando 'uvx' não encontrado.", None
    except Exception as e:
        import traceback
        err = traceback.format_exc()
        return f"❌ Erro durante a transcrição: {str(e)}\n\n{err}", None


def list_instruments():
    """Obtém lista de instrumentos disponíveis"""
    try:
        sys.path.insert(0, r'C:\Users\luisf\muscriptor-0.2.2\muscriptor-0.2.2')
        from muscriptor import TranscriptionModel
        model = TranscriptionModel.load_model(MODEL_PATH)
        # Tenta usar o list-instruments se disponível
    except:
        pass
    return ["acoustic_piano", "drums"]  # Lista básica


all_instruments = list_instruments()

with gr.Blocks(title="MuScriptor - Transcrição Musical") as demo:
    gr.Markdown("# 🎵 MuScriptor - Transcrição Musical")
    gr.Markdown(f"Modelo: **large** ({Path(MODEL_PATH).name})")
    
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
            
            transcribe_btn = gr.Button("🚀 Transcrever", variant="primary")
        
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
