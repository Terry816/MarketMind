import { create } from "zustand";

import type { User } from "../types/user";

interface AuthState {
  accessToken: string | null;
  isInitialized: boolean;
  user: User | null;
  login: (accessToken: string, user: User) => void;
  logout: () => void;
  setInitialized: (isInitialized: boolean) => void;
  setUser: (user: User | null) => void;
}

function readStoredUser(): User | null {
  const rawUser = localStorage.getItem("user");

  if (!rawUser) {
    return null;
  }

  try {
    return JSON.parse(rawUser) as User;
  } catch {
    localStorage.removeItem("user");
    return null;
  }
}

export const useAuthStore = create<AuthState>((set) => ({
  accessToken: localStorage.getItem("accessToken"),
  isInitialized: false,
  user: readStoredUser(),
  login: (accessToken, user) => {
    localStorage.setItem("accessToken", accessToken);
    localStorage.setItem("user", JSON.stringify(user));
    set({ accessToken, user, isInitialized: true });
  },
  logout: () => {
    localStorage.removeItem("accessToken");
    localStorage.removeItem("user");
    set({ accessToken: null, user: null, isInitialized: true });
  },
  setInitialized: (isInitialized) => set({ isInitialized }),
  setUser: (user) => {
    if (user) {
      localStorage.setItem("user", JSON.stringify(user));
    } else {
      localStorage.removeItem("user");
    }

    set({ user });
  },
}));
