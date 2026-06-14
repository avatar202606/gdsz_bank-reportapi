from flask import Flask, request, send_file, jsonify
from flask_cors import CORS
import os
import tempfile
import shutil

from process import process_report

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    return jsonify({'service': 'bank-report-api', 'status': 'ok'})

@app.route('/health')
def health():
    return jsonify({"status": "ok"}), 200

@app.route('/generate', methods=['POST'])
def generate():
    temp_dir = None
    try:
        template_file = request.files.get("template")
        report_date = request.form.get("reportDate", "")
        photo_count_str = request.form.get("photoCount", "4")
        photo_count = int(photo_count_str) if photo_count_str.isdigit() else 4

        # 收集上传的照片
        photos = []
        for i in range(photo_count):
            key = "photo_" + str(i)
            if key in request.files:
                photos.append(request.files[key])

        print(f"[generate] date={report_date}, photos={len(photos)}/{photo_count}")

        if not template_file:
            return jsonify({"success": False, "error": "missing template"}), 400

        if len(photos) != photo_count:
            msg = f"need {photo_count} photos, got {len(photos)}"
            return jsonify({"success": False, "error": msg}), 400

        if not report_date:
            return jsonify({"success": False, "error": "missing date"}), 400

        temp_dir = tempfile.mkdtemp()
        template_path = os.path.join(temp_dir, "template.docx")
        output_path = os.path.join(temp_dir, "output.docx")

        template_file.save(template_path)
        photo_paths = []
        for i, photo in enumerate(photos):
            p = os.path.join(temp_dir, f"photo_{i}.jpg")
            photo.save(p)
            photo_paths.append(p)

        print(f"[generate] files saved, processing...")

        success = process_report(template_path, photo_paths, report_date, output_path)

        if not success:
            return jsonify({"success": False, "error": "process failed"}), 500

        print(f"[generate] done, sending file...")

        filename = f"report_{report_date.replace('-', '')}.docx"
        return send_file(
            output_path,
            as_attachment=True,
            download_name=filename,
            mimetype="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )

    except Exception as e:
        print(f"[generate] error: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({"success": False, "error": str(e)}), 500

    finally:
        # 清理临时文件
        if temp_dir and os.path.exists(temp_dir):
            shutil.rmtree(temp_dir, ignore_errors=True)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
