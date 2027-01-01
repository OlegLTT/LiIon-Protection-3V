"""Validate and package the current KiCad bare-board Gerber/Excellon export.

Run with KiCad's bundled Python (pcbnew). See hardware/Gerber/README.md.
Does not modify the source board or place an order.
"""
from collections import Counter
import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile
import pcbnew as p


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--expected-source-sha256', help='Reject a source changed after the export snapshot')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    board_path = root / 'hardware/KiCad/LiIon-Protection-3V.kicad_pcb'
    cam = root / 'hardware/Gerber/Rev1.0_KiCad_24mm'
    output = root / 'hardware/Gerber/LiIon-Protection-3V_Rev1.0_24x14.5mm_Experimental_Gerber.zip'
    checks = root / 'docs/Testing/KiCad'
    source_digest = sha256(board_path)
    if args.expected_source_sha256:
        assert source_digest == args.expected_source_sha256, 'Source changed after export snapshot; export again'
    base = 'LiIon-Protection-3V'
    functions = {
        'F_Cu.gtl': 'Copper,L1,Top', 'B_Cu.gbl': 'Copper,L2,Bot',
        'F_Mask.gts': 'Soldermask,Top', 'B_Mask.gbs': 'Soldermask,Bot',
        'F_Silkscreen.gto': 'Legend,Top', 'B_Silkscreen.gbo': 'Legend,Bot',
        'Edge_Cuts.gm1': 'Profile,NP',
    }
    files = []
    for suffix, function in functions.items():
        path = cam / (base + '-' + suffix)
        text = path.read_text(encoding='utf-8')
        assert '%TF.FileFunction,' + function + '*%' in text, path.name
        assert '%FSLAX46Y46*%' in text and '%MOMM*%' in text, path.name
        assert '%TF.SameCoordinates,Original*%' in text and text.rstrip().endswith('M02*'), path.name
        files.append(path)

    outline = (cam / (base + '-Edge_Cuts.gm1')).read_text(encoding='utf-8')
    points = [(int(x)/1e6, int(y)/1e6) for x, y in re.findall(r'X(-?\d+)Y(-?\d+)D0[12]\*', outline)]
    assert len(points) == 5 and points[0] == points[-1], 'Outline is not a single closed rectangle'
    size = [max(pt[i] for pt in points)-min(pt[i] for pt in points) for i in (0, 1)]
    assert size == [24.0, 14.5], size
    b = p.LoadBoard(str(board_path))
    edges = [s for s in b.GetDrawings() if s.GetLayer() == p.Edge_Cuts]
    assert len(edges) == 1 and edges[0].GetShape() == p.SHAPE_T_RECT
    start, end = edges[0].GetStart(), edges[0].GetEnd()
    native_corners = {(p.ToMM(x), -p.ToMM(y)) for x in (start.x, end.x) for y in (start.y, end.y)}
    assert set(points) == native_corners, 'Gerber outline differs from native board'

    drill_path = cam / (base + '-PTH.drl')
    drill = drill_path.read_text(encoding='utf-8')
    assert 'METRIC' in drill and 'TF.FileFunction,Plated,1,2,PTH' in drill
    assert drill.rstrip().endswith('M30')
    tools = {int(n): float(d) for n, d in re.findall(r'^T(\d+)C([\d.]+)$', drill, re.M)}
    selected, hits = None, []
    for line in drill.splitlines():
        tool = re.fullmatch(r'T(\d+)', line)
        if tool:
            selected = int(tool[1])
        hit = re.fullmatch(r'X(-?[\d.]+)Y(-?[\d.]+)', line)
        if hit:
            assert selected in tools
            hits.append((float(hit[1]), float(hit[2]), tools[selected]))
    expected = []
    for f in b.GetFootprints():
        for pad in f.Pads():
            if pad.GetDrillSize().x:
                assert pad.GetAttribute() == p.PAD_ATTRIB_PTH
                assert pad.GetDrillSize().x == pad.GetDrillSize().y
                pos = pad.GetPosition()
                expected.append((p.ToMM(pos.x), -p.ToMM(pos.y), p.ToMM(pad.GetDrillSize().x)))
    for via in b.GetTracks():
        if isinstance(via, p.PCB_VIA):
            pos = via.GetPosition()
            expected.append((p.ToMM(pos.x), -p.ToMM(pos.y), p.ToMM(via.GetDrillValue())))
    assert len(hits) == len(expected) == 12
    remaining = list(hits)
    for hole in expected:
        match = next((h for h in remaining if all(abs(a-c) <= .00051 for a, c in zip(hole, h))), None)
        assert match is not None, ('Drill mismatch', hole)
        remaining.remove(match)
    assert not remaining
    npth = (cam / (base + '-NPTH.drl')).read_text(encoding='utf-8')
    assert not re.search(r'^X[-\d.]+Y[-\d.]+', npth, re.M)
    files.append(drill_path)

    drc = json.loads((checks / 'DRC.json').read_text(encoding='utf-8'))
    assert not drc['violations'] and not drc['unconnected_items'] and not drc['schematic_parity']
    assert sha256(board_path) == source_digest, 'Source changed during validation; export again'
    with zipfile.ZipFile(output, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for path in files:
            z.write(path, path.name)
    with zipfile.ZipFile(output) as z:
        assert z.testzip() is None
        assert sorted(z.namelist()) == sorted(f.name for f in files)
        for path in files:
            assert z.read(path.name) == path.read_bytes()
    digest = sha256(output)
    output.with_suffix('.zip.sha256').write_text(f'{digest}  {output.name}\n', encoding='utf-8', newline='\n')
    report = {
        'status': 'Experimental prototype fabrication export; hardware untested',
        'source': str(board_path.relative_to(root)).replace('\\', '/'),
        'source_sha256': source_digest, 'tool': 'KiCad 10.0.9',
        'snapshot_hash_verified': bool(args.expected_source_sha256),
        'gerber_creation_date': re.search(r'%TF.CreationDate,([^*]+)\*%', outline)[1],
        'outline_centerline_dimensions_mm': size,
        'outline_closed': True, 'outline_matches_native_board': True,
        'coordinate_system': 'absolute millimetres; Gerber 4.6; common origin; no additional mirroring',
        'gerber_layers': 7, 'copper_layers': 2,
        'plated_holes': len(hits), 'unplated_holes': 0,
        'drill_holes_match_native_board': True,
        'drill_counts_by_diameter_mm': dict(Counter(str(h[2]) for h in hits)),
        'drill_coordinate_tolerance_mm': .00051,
        'source_drc_date': drc['date'], 'drc_findings': 0,
        'unconnected_items': 0, 'schematic_parity_findings': 0,
        'archive': str(output.relative_to(root)).replace('\\', '/'),
        'archive_sha256': digest, 'archive_integrity': 'pass',
        'archive_files_sha256': {f.name: sha256(f) for f in files},
        'omitted_auxiliary_files': {
            base + '-NPTH.drl': 'Zero holes; empty file omitted from order ZIP',
            base + '-job.gbrjob': 'Optional native job retained beside raw files; its size includes the 0.05 mm outline stroke and finish is unspecified',
        },
        'stencil_or_assembly_files_in_archive': False,
        'hardware_tested': False, 'order_placed': False,
    }
    (checks / 'GERBER_EXPORT.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n')
    print(f'PASS: 7 Gerber layers, closed 24 x 14.5 mm outline, 12 PTH drills match native board\nZIP: {output}\nSHA256: {digest}')


if __name__ == '__main__':
    main()
