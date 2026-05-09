import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import Button from "./Button";

describe("Button", () => {
  it("renders button content", () => {
    render(<Button>Refresh status</Button>);

    expect(screen.getByRole("button", { name: "Refresh status" })).toBeInTheDocument();
  });
});
