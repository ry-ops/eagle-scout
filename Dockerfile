# eagle-scout - Docker Scout MCP Server
# Multi-stage build for minimal production image

# Keep on the latest Go patch: most findings here are in the Go standard library
FROM golang:1.27.5-alpine AS builder

WORKDIR /app

# Install build dependencies
RUN apk add --no-cache git

# Copy go mod files
COPY go.mod go.sum* ./

# Download dependencies
RUN go mod download

# Copy source code
COPY . .

# Build the binary
RUN CGO_ENABLED=0 GOOS=linux go build -ldflags="-s -w" -o /eagle-scout ./cmd/eagle-scout

# Production stage - use docker CLI image as base for scout access
# Pinned: bump it when the CVE gate in CI reports findings in the Docker CLI
FROM docker:29.10.2-cli

LABEL org.opencontainers.image.title="eagle-scout"
LABEL org.opencontainers.image.description="MCP server for Docker Scout - container security scanning"
LABEL org.opencontainers.image.source="https://github.com/ry-ops/eagle-scout"
LABEL org.opencontainers.image.licenses="MIT"

# Pick up Alpine fixes newer than the base image
RUN apk upgrade --no-cache

# Docker Scout CLI plugin, pinned. CI checks that it still has every command and flag we call.
COPY --from=docker/scout-cli:1.30.0 /docker-scout /usr/libexec/docker/cli-plugins/docker-scout

# Copy binary from builder
COPY --from=builder /eagle-scout /usr/local/bin/eagle-scout

# Create non-root user
RUN adduser -D -u 1001 scout

USER scout

ENTRYPOINT ["/usr/local/bin/eagle-scout"]
