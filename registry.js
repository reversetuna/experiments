// The homepage is built from this file.
// To publish a new experiment: make a folder for it, then add one entry to ENTRIES.

window.SITE = {
  title: "Experiments",
  tagline: "Demos, simulations, and odd ideas.",
  noun: "experiment",
  nounPlural: "experiments",
  source: "https://github.com/reversetuna/experiments"
};

// One entry per experiment. Fields:
//   name         Short capitalized name, for example "Double Pendulum"
//   path         Folder name with a trailing slash, for example "double-pendulum/"
//   description  One plain sentence saying what it does
//   category     Optional section name on the homepage, for example "Simulations"
window.ENTRIES = [
  {
    name: "Order Queue Bottleneck",
    path: "order-queue/",
    description: "Orders stack up in a queue while three parts are built at different rates. Building more of a part that is not the bottleneck ships nothing extra.",
    category: "Simulations"
  },
  {
    name: "Assembly Instructions",
    path: "assembly/",
    description: "Draft work instruction for a frame assembly, with labeled exploded views.",
    category: "Documentation"
  },
  {
    name: "Jog and Vision Tester",
    path: "jog-vision/",
    description: "Jog a motion controller over Web Serial and switch its lights, air, and feeders, next to a live camera view with exposure control.",
    category: "Hardware"
  },
  {
    name: "Camera Optics Checker",
    path: "optics/",
    description: "Check a camera, lens, and ring light setup for small part resolution, parts that do not fit the view, lights blocking the view, and reflections of the lights.",
    category: "Optics"
  }
];
