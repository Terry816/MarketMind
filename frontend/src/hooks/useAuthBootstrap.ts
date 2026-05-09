import { useEffect } from "react";

import { getCurrentUser } from "../services/authService";
import { useAuthStore } from "../stores/authStore";

export function useAuthBootstrap() {
  const accessToken = useAuthStore((state) => state.accessToken);
  const logout = useAuthStore((state) => state.logout);
  const setInitialized = useAuthStore((state) => state.setInitialized);
  const setUser = useAuthStore((state) => state.setUser);
  const user = useAuthStore((state) => state.user);

  useEffect(() => {
    let isMounted = true;

    async function bootstrap() {
      if (!accessToken) {
        setInitialized(true);
        return;
      }

      if (user) {
        setInitialized(true);
        return;
      }

      try {
        const currentUser = await getCurrentUser();

        if (isMounted) {
          setUser(currentUser);
          setInitialized(true);
        }
      } catch {
        if (isMounted) {
          logout();
        }
      }
    }

    void bootstrap();

    return () => {
      isMounted = false;
    };
  }, [accessToken, logout, setInitialized, setUser, user]);
}
