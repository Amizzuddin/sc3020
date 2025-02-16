#!/bin/bash

# ADD dependency scripts
. scripts/script_log_color.sh

EXTERNAL_WORKSPACE=~/$REPOSITORY/external

echo -e "${CYAN}Initialize external repository${NO_COLOR}"

INITIALIZE_WORKSPACE=$EXTERNAL_WORKSPACE/reference_1/project1
echo "Initializing '${INITIALIZE_WORKSPACE}'"
mkdir -p $INITIALIZE_WORKSPACE/build
cd $INITIALIZE_WORKSPACE/build && cmake .. && make
echo -e "${GREEN}Initializing '${INITIALIZE_WORKSPACE}' COMPLETED${NO_COLOR}"
