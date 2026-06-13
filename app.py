from flask import Flask
from flask import render_template
from flask import request
from flask import jsonify

from dotenv import load_dotenv

import os

from utils.pdf_loader import load_pdfs
from utils.vector_store import create_vector_db
from utils.rag_chain import create_chain


load_dotenv()

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)

qa_chain = None


@app.route("/")
def home():

    return render_template(
        "index.html"
    )


@app.route(
    "/upload",
    methods=["POST"]
)
def upload():

    global qa_chain

    try:

        files = (
            request.files
            .getlist("pdfs")
        )

        if not files:

            return jsonify({

                "message":

                "Select PDF first"

            })

        paths = []

        for file in files:

            save_path = (
                os.path.join(
                    UPLOAD_FOLDER,
                    file.filename
                )
            )

            file.save(
                save_path
            )

            paths.append(
                save_path
            )

        docs = (
            load_pdfs(
                paths
            )
        )

        vector_db = (
            create_vector_db(
                docs
            )
        )

        qa_chain = (
            create_chain(
                vector_db
            )
        )

        return jsonify({

            "message":

            "PDF uploaded successfully"

        })

    except Exception as e:

        print(e)

        return jsonify({

            "message":

            str(e)

        })


@app.route(
    "/chat",
    methods=["POST"]
)
def chat():

    global qa_chain

    try:

        if qa_chain is None:

            return jsonify({

                "answer":

                "Upload PDF first"

            })

        question = (
            request.json[
                "question"
            ]
        )

        result = (
            qa_chain.invoke({

                "question":

                question

            })
        )

        return jsonify({

            "answer":

            result[
                "answer"
            ]

        })

    except Exception as e:

        print(e)

        return jsonify({

            "answer":

            str(e)

        })


if __name__ == "__main__":

    print(
        "Server Started"
    )

    app.run(

        host=
        "127.0.0.1",

        port=
        5000,

        debug=
        False,

        use_reloader=
        False

    )