
# python src/main.py


def main():
    
    import threading
    import uvicorn
    import subprocess

    # Start FastAPI in a separate thread
    def start_fastapi():
        uvicorn.run("back-end.api-main:app", host="127.0.0.1", port=8000, reload=False)

    
    threading.Thread(target=start_fastapi, daemon=True).start()

    # Start Streamlit
    subprocess.run(["streamlit", "run", "src/front-end/streamlit-main.py"])


if __name__ == "__main__":
    main()