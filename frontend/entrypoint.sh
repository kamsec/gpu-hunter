# THIS_SCRIPT_NAME=$(basename $0)
# cd frontend
# if [ ! -d "node_modules/" ] || [ -z "$(ls -A node_modules/)" ]; then
#     echo "${THIS_SCRIPT_NAME}: node_modules/ does not exist, assuming first container startup"
#     # I spent 2 days debugging why node_modules/ was always empty after running container, it turns out its overwritten by mounted volume
#     # https://stackoverflow.com/questions/38425996/docker-compose-volume-on-node-modules-but-is-empty - tried these tips, but on my machine none works - different versions?
#     # there is no other way to get node_modules with its contents visible on host by just running RUN yarn install during build and later mounting
#     # I decided to run yarn install again after mounting on first container run then
#     yarn install
#     yarn run dev
# else
#     echo "${THIS_SCRIPT_NAME}: node_modules/ exists, skipping yarn install"
#     yarn run dev
# fi

# tail -f /dev/null
# echo "Running on ENVIRONMENT=$ENVIRONMENT"
# echo VITE_API_URL=$(printenv VITE_API_URL) > .env
# cd frontend
# if [ "$ENVIRONMENT" = "dev" ]; then
#     yarn run dev
# elif [ "$ENVIRONMENT" = "prod" ]; then
#     # tail -f /dev/null
#     yarn run build
# fi

