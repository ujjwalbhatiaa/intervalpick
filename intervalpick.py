"""Choose a maximum-weight set of nonoverlapping half-open intervals."""
import argparse
from bisect import bisect_right
import csv
from dataclasses import dataclass


@dataclass(frozen=True)
class Interval:
    name: str
    start: int
    end: int
    weight: int

    def __post_init__(self):
        if self.end <= self.start:
            raise ValueError('end must be greater than start')


def choose(intervals):
    """Return (total_weight, chosen_intervals) in O(n log n) time, O(n) space."""
    jobs = sorted(intervals, key=lambda j: (j.end, j.start, j.name, j.weight))
    ends = [j.end for j in jobs]
    best = [0] * (len(jobs) + 1)
    previous = [0] * len(jobs)
    take = [False] * len(jobs)
    for i, job in enumerate(jobs):
        p = previous[i] = bisect_right(ends, job.start, hi=i)
        included = job.weight + best[p]
        take[i] = included > best[i]
        best[i + 1] = included if take[i] else best[i]
    chosen = []
    i = len(jobs)
    while i:
        if take[i - 1]:
            chosen.append(jobs[i - 1])
            i = previous[i - 1]
        else:
            i -= 1
    return best[-1], chosen[::-1]


def read_jobs(source):
    rows = csv.DictReader(source)
    if rows.fieldnames != ['name', 'start', 'end', 'weight']:
        raise ValueError('expected CSV header: name,start,end,weight')
    for row in rows:
        try:
            if not row['name'] or None in row:
                raise ValueError('invalid name or number of columns')
            yield Interval(row['name'], int(row['start']), int(row['end']), int(row['weight']))
        except (ValueError, TypeError) as exc:
            raise ValueError(f'CSV line {rows.line_num}: {exc}') from exc


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', help='CSV with name,start,end,weight columns')
    args = parser.parse_args()
    try:
        with open(args.input, encoding='utf-8', newline='') as source:
            total, jobs = choose(read_jobs(source))
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(f'Total weight: {total}')
    for job in jobs:
        print(f'{job.name}: [{job.start}, {job.end}) ({job.weight})')


if __name__ == '__main__':
    main()
