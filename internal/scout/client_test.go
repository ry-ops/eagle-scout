package scout

import (
	"os"
	"path/filepath"
	"strings"
	"testing"
)

// fakeClient returns a client whose "docker" is the given shell script.
func fakeClient(t *testing.T, script string) *Client {
	t.Helper()
	path := filepath.Join(t.TempDir(), "docker")
	if err := os.WriteFile(path, []byte("#!/bin/sh\n"+script+"\n"), 0o755); err != nil {
		t.Fatal(err)
	}
	return &Client{dockerPath: path}
}

func TestAttestationList(t *testing.T) {
	c := fakeClient(t, `echo "$@"`)

	out, err := c.AttestationList("alpine:3", AttestationOptions{})
	if err != nil {
		t.Fatal(err)
	}
	if got := strings.TrimSpace(out.RawOutput); got != "scout attestation list alpine:3" {
		t.Errorf("ran docker %q", got)
	}
	if out.Action != "list" || !out.Success {
		t.Errorf("unexpected result: %+v", out)
	}

	out, err = c.AttestationList("alpine:3", AttestationOptions{PredicateType: "https://slsa.dev/provenance/v1"})
	if err != nil {
		t.Fatal(err)
	}
	want := "scout attestation list alpine:3 --predicate-type https://slsa.dev/provenance/v1"
	if got := strings.TrimSpace(out.RawOutput); got != want {
		t.Errorf("ran docker %q, want %q", got, want)
	}
}

func TestListsReportFailure(t *testing.T) {
	c := fakeClient(t, `echo "partial output"; echo "no such image" >&2; exit 1`)

	if _, err := c.AttestationList("nope", AttestationOptions{}); err == nil {
		t.Error("AttestationList hid a failure")
	}
	if _, err := c.VexList("nope"); err == nil {
		t.Error("VexList hid a failure")
	}
}
