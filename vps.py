import argparse
import csv
import json
import sys
from pathlib import Path
from collections import Counter

from models import Hub, make_parcel
from algorithms import build_graph, shortest_route

# AI-assisted (ChatGPT); verification pending.
def load_bookings(path):
    hub = Hub("Vaigai Parcel Service")
    rejected = []

    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader, None)

        for row in reader:
            line = reader.line_num

            if not row or all(not value.strip() for value in row):
                continue

            try:
                if len(row) != 5:
                    raise ValueError("Expected 5 values")

                parcel_id, sender, destination, weight, service = [
                    value.strip() for value in row
                ]

                parcel = make_parcel(
                    parcel_id, sender, destination,
                    float(weight), service
                )

                hub.add(parcel)

            except ValueError as error:
                rejected.append({
                    "line": line,
                    "reason": str(error)
                })

    return hub, rejected

# AI-assisted (ChatGPT); verification pending.
def summary(path):
    hub, rejected = load_bookings(path)
    counts = Counter(p.service for p in hub)

    services = ", ".join(
        f"{name}={counts[name]}"
        for name in sorted(counts)
    )

    print(f"Valid bookings: {len(hub)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Total charge: Rs {hub.total_revenue()}")
    print(f"By service: {services}")

    return 0

# AI-assisted (ChatGPT); verification pending.
def export(path, output):
    hub, rejected = load_bookings(path)

    report = {
        "valid_count": len(hub),
        "rejected": rejected,
        "total_charge": hub.total_revenue(),
        "parcels": [p.to_dict() for p in hub]
    }

    output_path = Path(output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print(f"Wrote {output} ({len(hub)} parcels)")
    return 0

# AI-assisted (ChatGPT); verification pending.
# AI-assisted (ChatGPT); verification pending.
def route(start, end, roads):
    with open(roads, newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader, None)
        rows = [
            (a.strip(), b.strip(), int(km))
            for a, b, km in reader
        ]

    graph = build_graph(rows)
    distance, path = shortest_route(graph, start, end)

    if distance is None:
        print(f"No route from {start} to {end}")
    else:
        print(f"{' -> '.join(path)} ({distance:g} km)")

    return 0

# AI-assisted (ChatGPT); verification pending.
# AI-assisted (ChatGPT); verification pending.
def main(argv=None):
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(
        dest="command", required=True
    )

    s = commands.add_parser("summary")
    s.add_argument("bookings")

    e = commands.add_parser("export")
    e.add_argument("bookings")
    e.add_argument("output")

    r = commands.add_parser("route")
    r.add_argument("start")
    r.add_argument("end")
    r.add_argument("--roads", default="data/roads.csv")

    args = parser.parse_args(argv)

    try:
        if args.command == "summary":
            return summary(args.bookings)

        elif args.command == "export":
            return export(args.bookings, args.output)

        elif args.command == "route":
            return route(args.start, args.end, args.roads)

    except FileNotFoundError as error:
        print(f"Error: file not found: {error.filename}", file=sys.stderr)
        return 1

    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())