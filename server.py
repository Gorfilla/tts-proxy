from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return 'SesAI TTS Proxy - OK'

@app.route('/tts', methods=['POST', 'OPTIONS'])
def tts():
    # CORS
    if request.method == 'OPTIONS':
        r = app.make_default_options_response()
        r.headers['Access-Control-Allow-Origin'] = '*'
        r.headers['Access-Control-Allow-Headers'] = 'Content-Type, X-Api-Key'
        r.headers['Access-Control-Allow-Methods'] = 'POST, OPTIONS'
        return r

    api_key = request.headers.get('X-Api-Key')
    body    = request.get_json()

    if not api_key:
        return jsonify({'error': 'Missing API key'}), 400

    try:
        res = requests.post(
            'https://api.minimaxi.chat/v1/t2a_v2',
            headers={
                'Authorization': f'Bearer {api_key}',
                'Content-Type': 'application/json'
            },
            json={
                'model': 'speech-02-hd',
                'text': body.get('text', ''),
                'stream': False,
                'voice_setting': {
                    'voice_id': 'Turkish_Gravelly_Storyteller_v3',
                    'speed': body.get('speed', 1.0),
                    'vol':   body.get('vol', 7),
                    'pitch': body.get('pitch', 0),
                },
                'audio_setting': {
                    'sample_rate': 32000,
                    'bitrate': 128000,
                    'format': 'mp3',
                    'channel': 1,
                }
            },
            timeout=60
        )
        data = res.json()
    except Exception as e:
        return jsonify({'error': str(e)}), 500

    response = jsonify(data)
    response.headers['Access-Control-Allow-Origin'] = '*'
    return response, res.status_code

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
