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