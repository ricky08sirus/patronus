#!/bin/bash

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

# ── Activate venv helper ─────────────────────
activate() {
    if [ ! -d "venv" ]; then
        echo -e "${RED}✗ venv not found. Run: ./setup.sh install${NC}"
        exit 1
    fi
    source venv/bin/activate
}

install() {
    if ! command -v python3 &> /dev/null; then
        echo -e "${RED}✗ Python3 not found${NC}"
        exit 1
    fi
    echo -e "${GREEN}✓ Python: $(python3 --version)${NC}"

    if [ -d "venv" ]; then
        echo -e "${GREEN}✓ venv already exists. Skipping.${NC}"
    else
        python3 -m venv venv
        echo -e "${GREEN}✓ venv created${NC}"
    fi

    source venv/bin/activate

    if pip show fastapi &> /dev/null; then
        echo -e "${GREEN}✓ Packages already installed. Skipping.${NC}"
    else
        pip install fastapi uvicorn pytest httpx --quiet
        echo -e "${GREEN}✓ Packages installed${NC}"
    fi

    echo -e "\n${GREEN}✅ Done! Run: ./setup.sh dev${NC}"
}

dev() {
    activate
    echo -e "${YELLOW}► Starting dev server...${NC}"
    uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
}

test() {
    activate
    echo -e "${YELLOW}► Running tests...${NC}"
    pytest tests/ -v -s
}

case "$1" in
    install) install ;;
    dev)     dev ;;
    test)    test ;;
    *)
        echo -e "${YELLOW}Usage:${NC}"
        echo "  ./setup.sh install  → setup"
        echo "  ./setup.sh dev      → run server"
        echo "  ./setup.sh test     → run tests"
        ;;
esac
