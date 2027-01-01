# Footage manifest

These are review proxies, not the 4K masters. Claude cannot reach Jason's Mac, and the 4K masters are too large for this repo.

Each filename is `CLIP_SOURCEIN-SOURCEOUT.mp4`, in seconds of that camera clip.

Time mapping: source time = file start time in the filename + time inside the proxy.
Example: in `0030_0375.00-0405.60.mp4`, proxy time 10.00 s is 0030 source time 385.00 s.

Format: 1920x1080, H.264, 59.94 fps, original camera audio as AAC. 0025 and 0031 are stored upright. Their camera files carry a rotation flag that turns them upside down if it is applied, so that flag was removed and the pixels are the upright picture.

Quality: the used spans were taken from the 4K masters and scaled to 1080p. Some +/-10 s handles were not available in 4K on this computer. Those handle seconds come from the 1280x720 camera proxies, or from an 854x480 proxy for 0025, scaled up to 1920x1080. They are softer. Do not treat a handle as 4K.

0021 is not included, because it contains the phone map and the spoken road name.

| Proxy | Role | Master |
|---|---|---|
| `footage/0025_0058.70-0087.90.mp4` | used opening RossFit lights + walk, +/-10s | DJI_20261228192942_0025_D.MP4 |
| `footage/0030_0375.00-0405.60.mp4` | used jump rope / New Year Revolution, +/-10s | DJI_20261228194847_0030_D.MP4 |
| `footage/0030_0330.70-0353.30.mp4` | used teach line, +/-10s | DJI_20261228194847_0030_D.MP4 |
| `footage/0028_0209.00-0238.50.mp4` | used hang-clean coaching, +/-10s | DJI_20261228193807_0028_D.MP4 |
| `footage/0030_0138.80-0174.95.mp4` | used support line, +/-10s | DJI_20261228194847_0030_D.MP4 |
| `footage/0030_0500.42-0549.05.mp4` | used pistol squat plus pistol explanation candidate, +/-10s | DJI_20261228194847_0030_D.MP4 |
| `footage/0030_0000.00-0027.40.mp4` | used squats, +/-10s | DJI_20261228194847_0030_D.MP4 |
| `footage/0031_0348.05-0407.90.mp4` | used chained lunges and lunges out, +/-10s | DJI_20261228200154_0031_D.MP4 |
| `footage/0031_0433.00-0465.62.mp4` | used lunges back and finish, +/-10s | DJI_20261228200154_0031_D.MP4 |
| `footage/0031_0252.55-0275.45.mp4` | used cheat-line audio source, +/-10s | DJI_20261228200154_0031_D.MP4 |
| `footage/0030_0440.92-0481.40.mp4` | used close line plus killing-it / stretch candidates, +/-10s | DJI_20261228194847_0030_D.MP4 |
| `footage/0028_0145.00-0203.95.mp4` | candidate hang-clean teaching | DJI_20261228193807_0028_D.MP4 |
| `footage/0031_0162.00-0207.00.mp4` | candidate lunges intro | DJI_20261228200154_0031_D.MP4 |
| `footage/0030_0560.54-0623.00.mp4` | candidate later pistol / balance work | DJI_20261228194847_0030_D.MP4 |
| `footage/0028_0078.58-0106.51.mp4` | candidate hang-clean setup | DJI_20261228193807_0028_D.MP4 |
| `footage/0030_0305.29-0337.00.mp4` | candidate before teach | DJI_20261228194847_0030_D.MP4 |

## Piece quality inside each proxy

### 0025_0058.70-0087.90.mp4

Requested source range: 0025 58.70–87.90

- 58.70–58.98: 480p camera proxy, scaled up to 1080p (handle only)
- 58.98–62.78: 4K master, scaled to 1080p
- 62.78–65.96: 4K master, scaled to 1080p
- 65.96–67.55: 4K master, scaled to 1080p
- 67.55–73.01: 4K master, scaled to 1080p
- 73.01–78.02: 4K master, scaled to 1080p
- 78.02–80.16: 4K master, scaled to 1080p
- 80.16–83.55: 480p camera proxy, scaled up to 1080p (handle only)
- 83.55–86.42: 4K master, scaled to 1080p
- 86.42–87.90: 480p camera proxy, scaled up to 1080p (handle only)

### 0030_0375.00-0405.60.mp4

Requested source range: 0030 375.00–405.60

- 375.00–379.35: 720p camera proxy, scaled up to 1080p (handle only)
- 379.35–384.98: 4K master, scaled to 1080p
- 384.98–390.49: 4K master, scaled to 1080p
- 390.49–395.99: 4K master, scaled to 1080p
- 395.99–405.60: 720p camera proxy, scaled up to 1080p (handle only)

### 0030_0330.70-0353.30.mp4

Requested source range: 0030 330.70–353.30

- 330.70–340.31: 720p camera proxy, scaled up to 1080p (handle only)
- 340.31–344.49: 4K master, scaled to 1080p
- 344.49–353.30: 720p camera proxy, scaled up to 1080p (handle only)

### 0028_0209.00-0238.50.mp4

Requested source range: 0028 209.00–238.50

- 209.00–211.96: 4K master, scaled to 1080p
- 211.96–215.51: 4K master, scaled to 1080p
- 215.51–220.50: 4K master, scaled to 1080p
- 220.50–223.61: 4K master, scaled to 1080p
- 223.61–227.52: 4K master, scaled to 1080p
- 227.52–230.02: 4K master, scaled to 1080p
- 230.02–238.50: 720p camera proxy, scaled up to 1080p (handle only)

### 0030_0138.80-0174.95.mp4

Requested source range: 0030 138.80–174.95

- 138.80–148.12: 720p camera proxy, scaled up to 1080p (handle only)
- 148.12–153.98: 4K master, scaled to 1080p
- 153.98–159.49: 4K master, scaled to 1080p
- 159.49–164.99: 4K master, scaled to 1080p
- 164.99–174.95: 720p camera proxy, scaled up to 1080p (handle only)

### 0030_0500.42-0549.05.mp4

Requested source range: 0030 500.42–549.05

- 500.42–508.97: 720p camera proxy, scaled up to 1080p (handle only)
- 508.97–514.99: 4K master, scaled to 1080p
- 514.99–520.49: 4K master, scaled to 1080p
- 520.49–524.49: 4K master, scaled to 1080p
- 524.49–533.50: 720p camera proxy, scaled up to 1080p (handle only)
- 533.50–539.18: 4K master, scaled to 1080p
- 539.18–540.54: 720p camera proxy, scaled up to 1080p (handle only)
- 540.54–549.05: 720p camera proxy, scaled up to 1080p (handle only)

### 0030_0000.00-0027.40.mp4

Requested source range: 0030 0.00–27.40

- 0.00–1.96: 720p camera proxy, scaled up to 1080p (handle only)
- 1.96–7.99: 4K master, scaled to 1080p
- 7.99–13.49: 4K master, scaled to 1080p
- 13.49–17.98: 4K master, scaled to 1080p
- 17.98–27.40: 720p camera proxy, scaled up to 1080p (handle only)

### 0031_0348.05-0407.90.mp4

Requested source range: 0031 348.05–407.90

- 348.05–357.85: 720p camera proxy, scaled up to 1080p (handle only)
- 357.85–363.52: 4K master, scaled to 1080p
- 363.52–369.00: 4K master, scaled to 1080p
- 369.00–374.51: 4K master, scaled to 1080p
- 374.51–380.01: 4K master, scaled to 1080p
- 380.01–383.62: 4K master, scaled to 1080p
- 383.62–389.01: 4K master, scaled to 1080p
- 389.01–394.52: 4K master, scaled to 1080p
- 394.52–398.51: 4K master, scaled to 1080p
- 398.51–407.90: 720p camera proxy, scaled up to 1080p (handle only)

### 0031_0433.00-0465.62.mp4

Requested source range: 0031 433.00–465.62

- 433.00–440.94: 720p camera proxy, scaled up to 1080p (handle only)
- 440.94–446.51: 4K master, scaled to 1080p
- 446.51–452.01: 4K master, scaled to 1080p
- 452.01–455.70: 4K master, scaled to 1080p
- 455.70–465.62: not available; source ends before this time

### 0031_0252.55-0275.45.mp4

Requested source range: 0031 252.55–275.45

- 252.55–263.00: 720p camera proxy, scaled up to 1080p (handle only)
- 263.00–267.62: 4K master, scaled to 1080p
- 267.62–275.45: 720p camera proxy, scaled up to 1080p (handle only)

### 0030_0440.92-0481.40.mp4

Requested source range: 0030 440.92–481.40

- 440.92–460.93: 720p camera proxy, scaled up to 1080p (handle only)
- 460.93–466.50: 4K master, scaled to 1080p
- 466.50–471.98: 4K master, scaled to 1080p
- 471.98–474.19: 4K master, scaled to 1080p
- 474.19–480.48: 720p camera proxy, scaled up to 1080p (handle only)
- 480.48–481.40: 720p camera proxy, scaled up to 1080p (handle only)

### 0028_0145.00-0203.95.mp4

Requested source range: 0028 145.00–203.95

- 145.00–177.17: 720p camera proxy, scaled up to 1080p (handle only)
- 177.17–183.02: 4K master, scaled to 1080p
- 183.02–188.50: 4K master, scaled to 1080p
- 188.50–191.51: 4K master, scaled to 1080p
- 191.51–193.22: 4K master, scaled to 1080p
- 193.22–196.60: 720p camera proxy, scaled up to 1080p (handle only)
- 196.60–200.58: 4K master, scaled to 1080p
- 200.58–203.95: 4K master, scaled to 1080p

### 0031_0162.00-0207.00.mp4

Requested source range: 0031 162.00–207.00

- 162.00–180.18: 720p camera proxy, scaled up to 1080p (handle only)
- 180.18–207.00: 720p camera proxy, scaled up to 1080p (handle only)

### 0030_0560.54-0623.00.mp4

Requested source range: 0030 560.54–623.00

- 560.54–570.54: 720p camera proxy, scaled up to 1080p (handle only)
- 570.54–576.49: 4K master, scaled to 1080p
- 576.49–582.00: 4K master, scaled to 1080p
- 582.00–587.50: 4K master, scaled to 1080p
- 587.50–592.99: 4K master, scaled to 1080p
- 592.99–598.49: 4K master, scaled to 1080p
- 598.49–603.99: 4K master, scaled to 1080p
- 603.99–609.49: 4K master, scaled to 1080p
- 609.49–615.00: 4K master, scaled to 1080p
- 615.00–620.48: 4K master, scaled to 1080p
- 620.48–623.00: 4K master, scaled to 1080p

### 0028_0078.58-0106.51.mp4

Requested source range: 0028 78.58–106.51

- 78.58–88.58: 720p camera proxy, scaled up to 1080p (handle only)
- 88.58–94.51: 4K master, scaled to 1080p
- 94.51–96.51: 4K master, scaled to 1080p
- 96.51–106.51: 720p camera proxy, scaled up to 1080p (handle only)

### 0030_0305.29-0337.00.mp4

Requested source range: 0030 305.29–337.00

- 305.29–315.29: 720p camera proxy, scaled up to 1080p (handle only)
- 315.29–320.98: 4K master, scaled to 1080p
- 320.98–326.49: 4K master, scaled to 1080p
- 326.49–327.00: 4K master, scaled to 1080p
- 327.00–337.00: 720p camera proxy, scaled up to 1080p (handle only)

## Not included

- 0021, the car/GPS clip, excluded for privacy.
- 0025 before 58.70 s, which includes the license plate at 0:37–0:40 and the neighbour sign.
- 0031 after about 455.72 s, because the available source ends there. The requested handle to 465.62 s does not exist.

