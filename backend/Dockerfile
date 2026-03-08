FROM alpine:latest

ARG PB_VERSION=0.35.0

RUN apk add --no-cache \
    unzip \
    ca-certificates

# Copy local pocketbase binary
COPY pocketbase /usr/local/bin/pocketbase
RUN chmod +x /usr/local/bin/pocketbase

# Create a volume for data
VOLUME /pb/pb_data

WORKDIR /pb

EXPOSE 8090

# Start PocketBase
CMD ["/usr/local/bin/pocketbase", "serve", "--http=0.0.0.0:8090", "--dir=/pb/pb_data", "--publicDir=/pb/pb_public"]
