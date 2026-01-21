from model import analyze_sentiment
import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel,
    QPushButton, QTextEdit, QVBoxLayout
)

class SentimentApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Sentiment Analyzer")
        self.resize(400, 300)

        # Text input
        self.input_text = QTextEdit()
        self.input_text.setPlaceholderText("Enter text here...")

        # Button
        self.analyze_button = QPushButton("Analyze Sentiment")
        self.analyze_button.clicked.connect(self.on_analyze_clicked)

        # Result label
        self.result_label = QLabel("Result will appear here")

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(self.input_text)
        layout.addWidget(self.analyze_button)
        layout.addWidget(self.result_label)

        self.setLayout(layout)

    def on_analyze_clicked(self):
        text = self.input_text.toPlainText()

        if not text.strip():
            self.result_label.setText("Please enter some text.")
            return

        # Temporary logic (AI will come later)
        result = analyze_sentiment(text)
        self.result_label.setText(f"Sentiment: {result}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SentimentApp()
    window.show()
    sys.exit(app.exec_())
