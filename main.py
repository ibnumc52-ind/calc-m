from pathlib import Path
import webview


def main():
    app_dir = Path(__file__).resolve().parent
    html_file = app_dir / "CalcM.html"

    if not html_file.is_file():
        raise FileNotFoundError(
            f"CalcM.html tidak ditemukan di folder yang sama:\n{html_file}"
        )

    webview.create_window(
        title="CalcM",
        url=html_file.as_uri(),
        width=720,
        height=560,
        min_size=(620, 500),
        background_color="#171c1e",
        resizable=True,
    )

    webview.start()


if __name__ == "__main__":
    main()
