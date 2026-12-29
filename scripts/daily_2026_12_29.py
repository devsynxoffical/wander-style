"""Daily run 2026-12-29: internal link cluster for the restaurant menu pages (all on page 2)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from daily_2026_12_26 import add_link

W = "https://wanderandstyles.com/"
if __name__ == "__main__":
    add_link(2176, r"FAQ|Final Thoughts",
        f'<p>Comparing takeout options? See our <a href="{W}panda-express-menu-guide/">Panda Express menu guide</a> for family meal and combo options, '
        f'and the <a href="{W}peets-coffee-menu/">Peet\'s Coffee menu</a> if you are planning breakfast or a coffee run.</p>')
    add_link(2184, r"FAQ|Final Thoughts|Conclusion",
        f'<p>More menu guides: <a href="{W}peets-coffee-menu/">Peet\'s Coffee menu with drinks and food</a>.</p>')
    add_link(2187, r"FAQ|Final Thoughts|Conclusion",
        f'<p>Looking for a full meal instead? See our <a href="{W}texas-roadhouse-family-meals/">Texas Roadhouse family meals guide</a> '
        f'and the <a href="{W}panda-express-menu-guide/">Panda Express menu guide</a>.</p>')
