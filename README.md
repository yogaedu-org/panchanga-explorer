# Pañchāṅga Explorer

An educational web application for understanding Vedic timekeeping systems.

> **Start here:** run the app via [Quick Start](#quick-start), read [CONTEXT.md](CONTEXT.md) for how it works, [CALCULATIONS.md](CALCULATIONS.md) for the astronomy, and [NOTES.md](NOTES.md) for verification research.

## Features

- Panchanga calculations (Tithi, Nakshatra, Masa) for any date and time
- Interactive visualizations comparing Solar, Lunar, and Tithi systems
- Location and timezone entry (the calculations do not yet use the coordinates)
- Educational overview for beginners ("Learn More" tab)
- Debug view for verification

## Quick Start

```bash
# Serve locally
python -m http.server 8000
# OR
npx serve -l 8000

# Open browser
open http://localhost:8000
```

`index.html` (served at `/`) is the main page. The Timeline View zoom controls only work on the split-view page, `index-split.html`.

There is no hosted copy at present; run it locally.

## Documentation

See [CONTEXT.md](CONTEXT.md) for complete technical documentation.

## License

MIT License
