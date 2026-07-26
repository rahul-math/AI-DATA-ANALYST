import { useEffect, useState } from "react";

const sections = [
  "dashboard",
  "upload",
  "charts",
  "insights",
  "chat",
  "about",
];

export default function useActiveSection() {
  const [activeSection, setActiveSection] = useState("dashboard");

  useEffect(() => {
    const observer = new IntersectionObserver(
      (entries) => {
        let visible = entries.find((entry) => entry.isIntersecting);

        if (visible) {
          setActiveSection(visible.target.id);
        }
      },
      {
        threshold: 0.4,
        rootMargin: "-80px 0px -40% 0px",
      }
    );

    sections.forEach((id) => {
      const element = document.getElementById(id);

      if (element) {
        observer.observe(element);
      }
    });

    return () => observer.disconnect();
  }, []);

  return activeSection;
}