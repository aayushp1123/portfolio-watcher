# Broad Street Hustle 3D

An original open-world browser game on the real street map of Philadelphia. Shops, schools, universities, teams and statues are made up. It is separate from the Portfolio Watcher app: nothing in `src/` at the repository root uses it.

- `src/` game code and assets. `src/k` holds parts modelled in Blender, `src/av` people, `src/m` materials and scanned props, `src/b` building footprints.
- `blender/` the Python scripts that made the models and map data. They read and write next to where they are run and need source downloads that are not in this repository.
- `tools/build.sh` bundles everything into `dist/`.
- `test/` a simulated-controller test pass, run with Playwright.

## Play it locally

    npm install && npm run build && npx serve dist

Xbox controller first; keyboard and mouse also work.

## Test

    PART=a npm test    # controls
    PART=b PL=1,3 npm test    # walk into businesses; PL picks places, KS picks kinds
    PART=c npm test    # homes, travel, memory
    PART=d npm test    # streaming smoothness

## Credits

- Map, buildings and place kinds: OpenStreetMap contributors and Overture Maps Foundation (ODbL).
- People: Microsoft Rocketbox (MIT). Some moves: Quaternius Universal Animation Library (CC0).
- Scanned props, materials and sky: Poly Haven (CC0). Cars: Zuujis (CC0).
- Fox: model CC0 by PixelMannen, rig and animation CC BY 4.0 by tomkranis.
- Flags: flag-icons (MIT). Engine: three.js (MIT).
