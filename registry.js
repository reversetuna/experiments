// The homepage is built from this file.
// To publish a new experiment: make a folder for it, then add one entry to ENTRIES.

window.SITE = {
  title: "Experiments",
  tagline: "A place to try things out. Demos, simulations, and odd ideas that run in your browser.",
  noun: "experiment",
  nounPlural: "experiments",
  source: "https://github.com/reversetuna/experiments",
  links: [
    { name: "Tools", url: "https://tools.reversetuna.com/" },
    { name: "Experiments", url: "https://exp.reversetuna.com/" }
  ]
};

// One entry per experiment. Fields:
//   name         Short capitalized name, for example "Feeder Throughput"
//   path         Folder name with a trailing slash, for example "feeder-throughput/"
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
    description: "Draft work instruction for a frame assembly, with labeled exploded views rendered from the FreeCAD assembly.",
    category: "Documentation"
  },
  {
    name: "Jog and Vision Tester",
    path: "jog-vision/",
    description: "Connect to a LumenPnP over Web Serial to jog it and run the lights, air, and Photon feeders, with a live camera view and exposure control.",
    category: "Hardware"
  }
];
