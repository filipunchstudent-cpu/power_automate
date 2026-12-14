import logging
import sys

from pad_rpa.workflow_entrypoint import execute_workflow_json


def main() -> int:
    logging.basicConfig(stream=sys.stderr, level=logging.INFO)
    print(execute_workflow_json(sys.stdin.read()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

