from flask import Flask, render_template, jsonify, request
import yt_dlp
import json
import os
from datetime import datetime
from threading import Thread
import time

app = Flask(__name__)

VIDEOS_CACHE_FILE = 'videos_cache.json'
EXTRACTION_STATUS = {
    'status': 'idle',
    'progress': 0,
    'total': 0,
    'current_video': '',
    'error': None
}

def is_short(duration):
    """Verifica se é um short (duração <= 60 segundos)"""
    return duration is not None and duration <= 60

def extract_videos_from_channel(channel_url):
    """Extrai todos os vídeos de um canal do YouTube"""
    global EXTRACTION_STATUS
    
    EXTRACTION_STATUS = {
        'status': 'extracting',
        'progress': 0,
        'total': 0,
        'current_video': '',
        'error': None
    }
    
    try:
        ydl_opts = {
            'quiet': False,
            'no_warnings': False,
            'extract_flat': 'in_playlist',
            'skip_download': True,
            'socket_timeout': 30,
        }
        
        all_videos = []
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Extraindo vídeos do canal: {channel_url}")
            
            # Normaliza URL do canal
            if not channel_url.endswith('/'):
                channel_url = channel_url + '/'
            
            # Extrai vídeos regulares
            videos_url = channel_url + 'videos' if not channel_url.endswith('/videos') else channel_url
            print(f"\n1. Extraindo vídeos de: {videos_url}")
            
            try:
                info = ydl.extract_info(videos_url, download=False)
                entries = info.get('entries', [])
                print(f"   → {len(entries)} vídeos encontrados")
                all_videos.extend(entries)
            except Exception as e:
                print(f"   → Erro ao extrair vídeos: {e}")
            
            # Extrai shorts
            shorts_url = channel_url + 'shorts' if not channel_url.endswith('/shorts') else channel_url
            print(f"\n2. Extraindo shorts de: {shorts_url}")
            
            try:
                info = ydl.extract_info(shorts_url, download=False)
                entries = info.get('entries', [])
                print(f"   → {len(entries)} shorts encontrados")
                all_videos.extend(entries)
            except Exception as e:
                print(f"   → Erro ao extrair shorts: {e}")
            
            EXTRACTION_STATUS['total'] = len(all_videos)
            print(f"\n✓ Total de vídeos a processar: {len(all_videos)}")
            
            videos = []
            for idx, entry in enumerate(all_videos):
                EXTRACTION_STATUS['progress'] = idx + 1
                
                # Verifica se entry é válida e tem ID
                if not entry or not isinstance(entry, dict):
                    continue
                
                video_id = entry.get('id')
                title = entry.get('title', 'Sem título')
                
                if not video_id:
                    continue
                
                EXTRACTION_STATUS['current_video'] = title
                
                # Constrói URL corretamente
                url = f"https://www.youtube.com/watch?v={video_id}"
                
                video_data = {
                    'url': url,
                    'title': title,
                    'duration': entry.get('duration', 0),
                    'upload_date': entry.get('upload_date', 'Desconhecido'),
                    'is_short': is_short(entry.get('duration')),
                    'type': 'Short' if is_short(entry.get('duration')) else 'Vídeo',
                    'video_id': video_id
                }
                
                videos.append(video_data)
                if (idx + 1) % 10 == 0:
                    print(f"[{idx + 1}/{len(all_videos)}] ✓ Processado")
        
        # Salva em cache
        with open(VIDEOS_CACHE_FILE, 'w', encoding='utf-8') as f:
            json.dump(videos, f, ensure_ascii=False, indent=2)
        
        EXTRACTION_STATUS['status'] = 'completed'
        print(f"\n✓ {len(videos)} vídeos extraídos com sucesso!")
        return videos
        
    except Exception as e:
        EXTRACTION_STATUS['status'] = 'error'
        EXTRACTION_STATUS['error'] = str(e)
        print(f"✗ Erro ao extrair vídeos: {e}")
        import traceback
        traceback.print_exc()
        return []

def load_videos_from_cache():
    """Carrega vídeos do cache se existir"""
    if os.path.exists(VIDEOS_CACHE_FILE):
        try:
            with open(VIDEOS_CACHE_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return []
    return []

@app.route('/')
def index():
    """Página principal"""
    return render_template('index.html')

@app.route('/api/extract', methods=['POST'])
def api_extract():
    """Inicia extração de vídeos do canal"""
    data = request.json
    channel_url = data.get('channel_url', '').strip()
    
    if not channel_url:
        return jsonify({'error': 'URL do canal é obrigatória'}), 400
    
    # Inicia extração em thread separada
    thread = Thread(target=extract_videos_from_channel, args=(channel_url,))
    thread.daemon = True
    thread.start()
    
    return jsonify({'status': 'iniciado'})

@app.route('/api/status')
def api_status():
    """Retorna status da extração"""
    return jsonify(EXTRACTION_STATUS)

@app.route('/api/videos')
def api_videos():
    """Retorna todos os vídeos em cache"""
    videos = load_videos_from_cache()
    return jsonify(videos)

@app.route('/api/filter', methods=['POST'])
def api_filter():
    """Filtra vídeos baseado em critérios"""
    data = request.json
    videos = load_videos_from_cache()
    
    # Filtros
    video_type = data.get('type', 'all')  # 'all', 'videos', 'shorts'
    search_term = data.get('search', '').lower()
    
    filtered = videos
    
    # Filtro por tipo
    if video_type == 'videos':
        filtered = [v for v in filtered if not v['is_short']]
    elif video_type == 'shorts':
        filtered = [v for v in filtered if v['is_short']]
    
    # Filtro por termo de busca (título)
    if search_term:
        filtered = [v for v in filtered if search_term in v['title'].lower()]
    
    return jsonify(filtered)

@app.route('/api/export', methods=['POST'])
def api_export():
    """Exporta links selecionados"""
    data = request.json
    selected_urls = data.get('urls', [])
    format_type = data.get('format', 'txt')  # 'txt', 'json', 'csv'
    
    if not selected_urls:
        return jsonify({'error': 'Nenhum link selecionado'}), 400
    
    if format_type == 'txt':
        content = '\n'.join(selected_urls)
        filename = f'youtube_links_{datetime.now().strftime("%Y%m%d_%H%M%S")}.txt'
        
    elif format_type == 'json':
        videos = load_videos_from_cache()
        selected_videos = [v for v in videos if v['url'] in selected_urls]
        content = json.dumps(selected_videos, ensure_ascii=False, indent=2)
        filename = f'youtube_links_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
        
    elif format_type == 'csv':
        videos = load_videos_from_cache()
        selected_videos = [v for v in videos if v['url'] in selected_urls]
        lines = ['URL,Título,Tipo,Duração (s)']
        for v in selected_videos:
            lines.append(f'"{v["url"]}","{v["title"]}","{v["type"]}",{v["duration"]}')
        content = '\n'.join(lines)
        filename = f'youtube_links_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
    
    return jsonify({
        'content': content,
        'filename': filename,
        'format': format_type
    })

@app.route('/api/clear-cache', methods=['POST'])
def api_clear_cache():
    """Limpa o cache de vídeos"""
    global EXTRACTION_STATUS
    try:
        if os.path.exists(VIDEOS_CACHE_FILE):
            os.remove(VIDEOS_CACHE_FILE)
        EXTRACTION_STATUS = {
            'status': 'idle',
            'progress': 0,
            'total': 0,
            'current_video': '',
            'error': None
        }
        return jsonify({'status': 'cache limpo'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
