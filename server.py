#!/usr/bin/env python3
"""
Serveur web pour Render.com
Version adaptée pour le déploiement cloud
"""
import os
from flask import Flask, render_template, send_from_directory, request, jsonify

app = Flask(__name__, template_folder='.')


@app.route('/')
def index():
    """Page d'accueil avec l'outil"""
    return send_from_directory('.', 'nettoyeur_csv.html')


@app.route('/api/clean-csv', methods=['POST'])
def clean_csv():
    """API pour nettoyer le CSV (optionnel, si vous voulez séparer front/back)"""
    try:
        data = request.get_json()
        csv_text = data.get('csv', '')

        # Ici vous pouvez appeler votre fonction de nettoyage
        # Pour l'instant, retournons le texte tel quel
        return jsonify({
            'success': True,
            'cleaned': csv_text,
            'message': 'CSV nettoyé avec succès'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400


@app.route('/<path:path>')
def serve_static(path):
    """Servir les fichiers statiques"""
    return send_from_directory('.', path)


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)